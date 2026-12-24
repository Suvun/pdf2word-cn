"""Run the public Skill exactly as a user would, using synthetic PDFs only."""
import json
from pathlib import Path
import subprocess
import sys

from docx import Document
from PIL import Image
import pytest

import fixtures
from pdf2word import office

SCRIPT = Path(__file__).resolve().parents[1] / "skills/pdf2word-cn/scripts/convert.py"


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)],
                          capture_output=True, text=True, encoding="utf-8")


def test_native_docx_and_no_overwrite(tmp_path):
    pdf = fixtures.make_worksheet(tmp_path / "测试 讲义.pdf")
    docx = pdf.with_suffix(".docx")
    result = run(pdf, "--no-check")
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["review"]["status"] == "skipped"
    assert Path(report["output"]) == docx
    assert report["blanks"] == 3 and report["emphasis"] == 9
    assert len(Document(docx).tables) == 1
    original = docx.read_bytes()
    assert run(pdf, "-o", docx).returncode != 0
    assert docx.read_bytes() == original


def test_reject_invalid_destination_and_bad_pdf(tmp_path):
    pdf = tmp_path / "bad.pdf"
    pdf.write_bytes(b"not a pdf")
    assert run(pdf, "-o", pdf).returncode != 0
    assert run(pdf).returncode != 0
    assert pdf.read_bytes() == b"not a pdf"
    assert not pdf.with_suffix(".docx").exists()


def test_scan_reports_limitation(tmp_path):
    pdf = tmp_path / "scan.pdf"
    Image.new("RGB", (600, 800), "white").save(pdf)
    report = json.loads(run(pdf, "--no-check").stdout)
    assert any("OCR" in line for line in report["warnings"])


@pytest.mark.parametrize("failed", [False, True])
def test_optional_renderer(tmp_path, monkeypatch, failed):
    monkeypatch.syspath_prepend(str(SCRIPT.parent))
    from convert import convert
    monkeypatch.setattr(office, "find_soffice", lambda: "missing-soffice" if failed else None)

    def unavailable(*args):
        raise RuntimeError("renderer unavailable")

    monkeypatch.setattr(office, "check", unavailable)
    report = convert(fixtures.make_worksheet(tmp_path / "test.pdf"))
    assert report["review"]["status"] == ("failed" if failed else "no_libreoffice")
    assert Path(report["output"]).is_file()
