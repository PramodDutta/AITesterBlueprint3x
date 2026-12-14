"""Assemble the single-file AI Tester Blueprint course. Uses the standard library."""
import base64
import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

sys.dont_write_bytecode = True
from lessons import lessons, notes

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PYTHON = ROOT / "chapter_11_Python_Learning"
ASSETS = PYTHON / "playbook_src"
GITHUB = "https://github.com/PramodDutta/AITesterBlueprint3x/"
OUTPUT = ROOT / "AI-Tester-Blueprint-3x.html"


def source_index():
    # A sparse checkout can still validate references to all tracked lessons.
    if (ROOT / ".git").exists():
        paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
        return set(paths.decode().split("\0"))
    return {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}


def prepare_lessons():
    files = source_index()
    folders = sorted({p.split("/")[0] for p in files if p.startswith("chapter_")})
    folders = folders[:18] + ["Project_Job_TRACKERAI"]

    def link(path):
        folder = path.endswith("/")
        if folder and not any(p.startswith(path) for p in files):
            raise FileNotFoundError(path)
        if not folder and path not in files:
            raise FileNotFoundError(path)
        return GITHUB + ("tree" if folder else "blob") + "/main/" + quote(path.rstrip("/"))

    result = []
    if len(lessons) != 19 or len(folders) != 19:
        raise ValueError("Expected 18 chapters and the bonus project")
    for n, item in enumerate(lessons, start=1):
        folder = folders[n - 1] + "/"
        if n <= 18 and not folder.startswith(f"chapter_{n:02}_"):
            raise ValueError(folder)
        if len(item["steps"]) != 3 or len(set(item["choices"])) != 3:
            raise ValueError(item["title"])
        order = (n * 7 + n // 3) % 3
        choices = item["choices"]
        result.append(dict(
            item, id=n, folder=link(folder),
            links={k: link(folder + v) for k, v in item["links"].items()},
            notes=[(k, v, link("learnings/" + filename))
                   for k, v, filename in notes.get(n, [])],
            choices=choices[-order:] + choices[:-order], answer=order,
        ))
    return result


def encoded(path):
    return base64.b64encode(path.read_bytes()).decode("ascii")


def fonts():
    for name in ("DM Sans", "JetBrains Mono", "Patrick Hand", "Caveat"):
        stem = ASSETS / "fonts" / name.lower().replace(" ", "-")
        face = encoded(stem.with_suffix(".woff2"))
        weight = "400" if name == "Patrick Hand" else "100 900"
        licence = stem.with_suffix(".LICENSE").read_text(encoding="utf-8").strip()
        yield f"/* {licence} */\n@font-face{{font-family:'{name}';font-weight:{weight};" \
              f"font-display:swap;src:url(data:font/woff2;base64,{face}) format('woff2')}}"


def build():
    book = PYTHON / "playbook/index.html"
    content = prepare_lessons()
    art = (ASSETS / "art.js").read_text(encoding="utf-8")
    drawings, marker, _ = art.partition("const palette =")
    if not marker or "const plane =" not in drawings:
        raise ValueError("Expected shared classroom illustrations in art.js")
    page = (HERE / "course.html").read_text(encoding="utf-8")
    for key, value in {
        "FONTS": "\n".join(fonts()),
        "CSS": (HERE / "course.css").read_text(encoding="utf-8"),
        "ART": drawings,
        "LESSONS": json.dumps(content, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c"),
        "PYTHON": encoded(book) if book.is_file() else "",
        "APP": (HERE / "course.js").read_text(encoding="utf-8"),
    }.items():
        if page.count("/*" + key + "*/") != 1:
            raise ValueError(key)
        page = page.replace("/*" + key + "*/", value)
    OUTPUT.write_text("\n".join(line.rstrip() for line in page.splitlines()) + "\n", encoding="utf-8")
    count = sum(len(item["links"]) for item in content)
    print(f"{OUTPUT.name} · {len(content)} lessons · {count} project links · "
          f"Python embedded: {book.is_file()}")


if __name__ == "__main__":
    build()
