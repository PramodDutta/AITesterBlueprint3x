"""Rebuild the Python playbook from the tracked chapter and classroom exercises."""
import argparse
import base64
import html
import json
import re

import advanced
import collections_lessons
import foundations
from labs import HERE, OUT, ZIP_ROOT, build_labs

lessons = [collections_lessons.overview, *foundations.lessons,
           *collections_lessons.lessons, *advanced.lessons]
STEMS = ["index", *(f"{n:02}-{l['id']}" for n, l in enumerate(lessons[1:], 1))]
PDF = "Python-for-Testers.pdf"


def b64(data):
    return base64.b64encode(data).decode("ascii")


def js(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def font_css():
    rules = []
    for slug, family, weight in (("dm-sans", "DM Sans", "100 900"),
                                 ("patrick-hand", "Patrick Hand", "400"),
                                 ("caveat", "Caveat", "400 700"),
                                 ("jetbrains-mono", "JetBrains Mono", "100 800")):
        font = HERE / "fonts" / slug
        license_text = font.with_suffix(".LICENSE").read_text().replace("*/", "* /")
        url = b64(font.with_suffix(".woff2").read_bytes())
        rules.append(f'/* {license_text} */\n@font-face{{font-family:"{family}";font-style:normal;'
                     f'font-weight:{weight};font-display:swap;src:url(data:font/woff2;base64,{url}) format("woff2")}}')
    return "\n".join(rules)


def check_lessons():
    assert len(lessons) == len(set(STEMS)) == 22
    for lesson in lessons:
        assert re.fullmatch(r"[a-z0-9-]+", lesson["id"])
        assert lesson["accent"] in lesson["title"] and len(lesson["points"]) == 3, lesson["id"]
        for d in lesson["demos"]:
            assert len(d["steps"]) in (3, 4) and all(len(s) == 5 for s in d["steps"]), d["file"]


def render(rows, data):
    template = (HERE / "guide.html").read_text().replace("/* EMBEDDED_FONTS */", font_css())
    for tag, name in (("ILLUSTRATIONS", "art.js"), ("APP_CODE", "app.js")):
        template = template.replace("// " + tag, (HERE / name).read_text())
    template = template.replace("// RUNNER", "const workerSource = " + js((HERE / "worker.js").read_text()) + ";")
    archive = b64(data)
    (OUT / (ZIP_ROOT + ".zip")).write_bytes(data)
    traces = [[[d[k] for k in ("name", "title", "note", "steps")] for d in l["demos"]] for l in lessons]
    total = sum(map(len, traces))
    for current, stem in enumerate(STEMS):
        # The combined edition contains the whole book. Individual handouts retain
        # the navigation index, their own code and the downloadable lab archive.
        meta = []
        for i, lesson in enumerate(lessons):
            keys = lesson.keys() - {"demos"} if current in (0, i) else {"id", "menu", "title"}
            meta.append({key: lesson[key] for key in sorted(keys)})
        def select(table):
            return [row if current in (0, i) else [] for i, row in enumerate(table)]
        keywords = [" ".join([*(f["name"] for f in row["originals"]), *(s[0] for s in trace)])
                    for row, trace in zip(rows, traces)]
        values = dict(single=current, stems=STEMS, lessons=meta, searchKeywords=keywords, files=select(rows),
                      traces=select(traces), totalExamples=total, archive=archive)
        script = "\n".join(f"const {key}={js(value)};" for key, value in values.items())
        page = template.replace("// CHAPTER_DATA", script).replace(
            "// LESSON_DATA", """const scenarios=traces.map(group=>group.map(example=>example[0]));
function stepsFor(i,s){return traces[i][s][3].map((row,j)=>["part"+j,row[4]])}""")
        page = page.replace("<title>Python ·", "<title>" + html.escape(lessons[current]["title"]) + " ·")
        (OUT / f"{stem}.html").write_text("\n".join(line.rstrip() for line in page.splitlines()) + "\n")
    readme = (HERE / "student-guide.md").read_text().replace("{{examples}}", str(total))
    for i, l in enumerate(lessons[1:], 1):
        stem = STEMS[i]
        originals = rows[i]["originals"]
        folder = originals[0]["folder"].split("/")[0]
        count = "1 file" if len(originals) == 1 else f"{len(originals)} files"
        readme += f"| {i:02} | {l['menu']} | [{count}](../{folder}/) | [HTML]({stem}.html) | [PDF]({stem}.pdf) |\n"
    (OUT / "README.md").write_text(readme)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html-only", action="store_true")
    parser.add_argument("--pdf-only", action="store_true")
    opts = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    check_lessons()
    if not opts.pdf_only:
        render(*build_labs(lessons))
    if not opts.html_only:
        from print_book import export
        export(OUT, STEMS, PDF)
