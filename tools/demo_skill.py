"""Export the synthetic sample and its previews separately from Skill bundles."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

from package_skill import DEST, ROOT, SKILL


def main():
    sys.path.insert(0, str(ROOT / "tests"))
    from fixtures import make_worksheet

    with TemporaryDirectory() as folder:
        source = make_worksheet(Path(folder) / "worksheet.pdf")
        result = subprocess.check_output(
            [sys.executable, str(SKILL / "scripts/convert.py"), str(source)],
            text=True, encoding="utf-8"
        )
        report = json.loads(result)
        review = report["review"]
        if review["status"] != "rendered":
            raise SystemExit(f"LibreOffice required for demo: {review}")
        if (report["tables"], report["blanks"], report["emphasis"],
                review["original_pages"], review["docx_pages"]) != (1, 3, 9, 2, 2):
            raise SystemExit("Check sample structure and pagination before export")
        DEST.mkdir(parents=True, exist_ok=True)
        with ZipFile(DEST / "demo.zip", "w", ZIP_DEFLATED) as archive:
            for item in [source, report["output"], *review["compare_images"]]:
                archive.write(item, Path(item).name)
        print(DEST / "demo.zip")


if __name__ == "__main__":
    main()
