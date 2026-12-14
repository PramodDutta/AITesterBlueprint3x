"""Build the offline LangGraph workshop with an embedded, reproducible code ZIP."""
import base64
import io
import json
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONTS = HERE.parents[1] / "chapter_11_Python_Learning/playbook_src/fonts"
ZIP_ROOT = "LangGraph-Chapter-18-Code"
PROGRAMS = [
    "00_login", "01_hello", "02_pipeline", "03_route", "04_retry", "05_parallel",
    "06_memory", "07_approval", "08_classify", "09_tools", "10_compare", "11_project",
]


def encode(data):
    return base64.b64encode(data).decode("ascii")


def font_css():
    for family in ("DM Sans", "Patrick Hand", "Caveat", "JetBrains Mono"):
        path = FONTS / family.lower().replace(" ", "-")
        licence = path.with_suffix(".LICENSE").read_text(encoding="utf-8").replace("*/", "* /")
        face = encode(path.with_suffix(".woff2").read_bytes())
        weight = "400" if family == "Patrick Hand" else "100 900"
        yield f"/* {licence.strip()} */\n@font-face{{font-family:'{family}';" \
              f"font-weight:{weight};font-display:swap;" \
              f"src:url(data:font/woff2;base64,{face}) format('woff2')}}"


def materials():
    files = []
    entries = {"README.md": HERE / "student.md", "requirements.txt": HERE / "requirements.txt"}
    for stem in PROGRAMS:
        program = HERE / "classroom" / (stem + ".py")
        log = HERE / "outputs" / (stem + ".txt")
        code = program.read_text(encoding="utf-8")
        compile(code, program.name, "exec")
        files.append(dict(name=program.name, code=code, output=log.read_text(encoding="utf-8").rstrip()))
        entries["classroom/" + program.name] = program
        entries["outputs/" + log.name] = log
    raw = io.BytesIO()
    with zipfile.ZipFile(raw, "w") as bundle:
        for name, source in entries.items():
            info = zipfile.ZipInfo(f"{ZIP_ROOT}/{name}", (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, source.read_bytes(), zipfile.ZIP_DEFLATED, compresslevel=9)
    return files, raw.getvalue()


def build():
    files, archive = materials()
    data = json.dumps(files, ensure_ascii=False).replace("<", "\\u003c")
    template = (HERE / "guide.html").read_text(encoding="utf-8")
    replacements = {
        "/* EMBEDDED_FONTS */": "\n".join(font_css()),
        "// CHAPTER_DATA": f'const files={data};\nconst archive="{encode(archive)}";',
        "// LESSON_DATA": (HERE / "content.js").read_text(encoding="utf-8"),
        "// ILLUSTRATIONS": (HERE / "art.js").read_text(encoding="utf-8"),
        "// APP_CODE": (HERE / "app.js").read_text(encoding="utf-8"),
    }
    for marker, value in replacements.items():
        if template.count(marker) != 1:
            raise ValueError("Unexpected template marker count for " + marker)
        template = template.replace(marker, value)
    output = HERE / "workshop.html"
    output.write_text("\n".join(line.rstrip() for line in template.splitlines()) + "\n", encoding="utf-8")
    print(f"Built {output.name} with {len(files)} walkthroughs and {len(archive)} bytes of ZIP data")


if __name__ == "__main__":
    build()
