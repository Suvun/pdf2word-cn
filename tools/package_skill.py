"""Build text-only submission archives from explicit files. Never publish."""
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
NAME = MANIFEST["name"]
VERSION = MANIFEST["version"]
SKILL = ROOT / "skills" / NAME
DEST = ROOT / "dist" / f"{NAME}-{VERSION}"
FILES = ("SKILL.md", "scripts/convert.py", "scripts/requirements.txt", "agents/openai.yaml")


def workbuddy(markdown):
    front, body = markdown.split("\n---\n", 1)
    common = front.split("\nmetadata:", 1)[0]
    fields = {
        "display_name": "中文讲义 PDF 转 Word",
        "display_name_en": "PDF to Word for Chinese Worksheets",
        "description_zh": "把文字型讲义和试卷转成可编辑 Word，尽量保留表格、填空线和原分页。",
        "description_en": "Rebuild editable DOCX tables and fill-in blanks from Chinese text PDFs.",
        "examples_zh": ["把这份学习单转成 Word，保留表格和填空线。", "转换这份讲义并核对分页。"],
        "examples_en": ["Convert this worksheet to DOCX with editable tables.",
                        "Convert this handout and check page breaks."],
        "version": VERSION,
        "author": MANIFEST["author"]["name"],
    }
    fields_yaml = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fields.items())
    return f"{common}\n{fields_yaml}\n---\n{body}".encode()


def build():
    files = {k: (SKILL / k).read_bytes() for k in FILES}
    files["LICENSE.txt"] = (ROOT / "LICENSE").read_bytes()
    md = files["SKILL.md"].decode()
    if f"\nname: {NAME}\n" not in md or f'\n  version: "{VERSION}"\n' not in md:
        raise ValueError("Skill and plugin name/version mismatch")
    DEST.mkdir(parents=True, exist_ok=True)
    sums = []
    for variant in ("standard", "folder", "workbuddy"):
        path = DEST / f"{NAME}-{variant}.zip"
        prefix = "" if variant == "standard" else NAME + "/"
        with ZipFile(path, "w") as archive:
            for key, data in files.items():
                if variant == "workbuddy":
                    if key.startswith("agents/"):
                        continue
                    if key == "SKILL.md":
                        data = workbuddy(md)
                info = ZipInfo(prefix + key)
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, data, compress_type=ZIP_DEFLATED)
        with ZipFile(path) as archive:
            if archive.testzip() is not None:
                raise ValueError(f"Bad archive: {path.name}")
        sums.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")
    (DEST / "SHA256SUMS").write_bytes(("\n".join(sums) + "\n").encode())
    print(DEST)


if __name__ == "__main__":
    build()
