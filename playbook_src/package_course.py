"""Bundle the verified student files without including any local project settings."""
import argparse
from base64 import b64decode
from io import BytesIO
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

from build import OUTPUT, PYTHON, LAB_ZIP, WORKSHOP, GITHUB

PREFIX = "AI-Tester-Blueprint-3x/"
START = """AI Tester Blueprint 3.x · The Testing Academy

Open AI-Tester-Blueprint-3x.html in a browser. The whole course, its two workshops and
the lab files are embedded. Use the 80-page PDF for printing or offline reading.

For class, extract Blueprint-labs.zip and open the Worksheet.md for the lesson number.
Record a prediction, compare with the result and attempt the challenge before reading
the answer key. For the last session, complete Final project/Brief.md.

The Python folder contains index.html, 21 separate lessons and their matching PDFs.
Python-for-Testers.pdf is the 86-page workbook. Extract Python-11-Code.zip and follow
its README.md with Python 3.12 to run the examples locally.

For Chapter 18, open LangGraph/Workshop.html or launch the workshop in the course.
Extract LangGraph-Chapter-18-Code.zip. Use its README.md to install the dependencies
and run the 12 examples with Python 3.12. Compare each result with the outputs folder.

Use Save notes for a copy of your work. The course saves progress locally when the
browser allows it. Reading and diagrams work offline. Optional browser Python, package
installation and GitHub links need an internet connection. Live project integrations
have separate setup instructions and may require paid services. Use sample data only.
"""


def package(out):
    if out.suffix.lower() != ".zip":
        raise ValueError("Choose a ZIP filename")
    book = PYTHON / "playbook"
    graph = WORKSHOP.read_bytes()
    code = b64decode(re.search(rb'const archive="([^"]+)";', graph).group(1), validate=True)
    entries = {
        "Start here.txt": START.encode(),
        OUTPUT.name: OUTPUT.read_bytes(),
        OUTPUT.with_suffix(".pdf").name: OUTPUT.with_suffix(".pdf").read_bytes(),
        LAB_ZIP.name: LAB_ZIP.read_bytes(),
        "LangGraph/Workshop.html": graph,
        "LangGraph/LangGraph-Chapter-18-Code.zip": code,
    }
    for filename in ("index.html", "Python-for-Testers.pdf", "Python-11-Code.zip", "README.md"):
        if not (book / filename).is_file():
            raise FileNotFoundError(filename)
    for ext in ("html", "pdf"):
        if len(list(book.glob(f"*.{ext}"))) != 22:
            raise ValueError(f"Expected 21 Python lessons and one combined {ext}")
    for path in sorted(book.iterdir()):
        if not path.is_file() or path.name.startswith("."):
            continue
        if path.suffix not in (".html", ".pdf") and path.name not in ("Python-11-Code.zip", "README.md"):
            continue
        data = path.read_bytes()
        if path.name == "README.md":
            url = GITHUB + "tree/main/chapter_11_Python_Learning/ex_"
            data = data.replace(b"](../ex_", ("](" + url).encode())
        entries["Python/" + path.name] = data
    out.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=out.parent) as temp:
        bundle = Path(temp) / "course.zip"
        with ZipFile(bundle, "w", ZIP_DEFLATED, compresslevel=9) as archive:
            for name, data in entries.items():
                archive.writestr(PREFIX + name, data)
        with ZipFile(bundle) as archive:
            for name, data in entries.items():
                if archive.read(PREFIX + name) != data:
                    raise ValueError(name)
                if name.endswith(".zip"):
                    with ZipFile(BytesIO(data)) as child:
                        if child.testzip() is not None:
                            raise ValueError(name)
        bundle.replace(out)
    print(f"Verified {len(entries)} files in {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Destination ZIP file, replaced after verification")
    package(parser.parse_args().output)
