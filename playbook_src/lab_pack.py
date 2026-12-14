"""Generate the offline exercise pack from the same reviewed steps as the HTML."""
from io import BytesIO
import json
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from reference import case

# Keep the optional live judge example out of pytest's default collection.
python_steps = {
    7: (2, 3), 8: (3,), 10: (1, 2), 11: (1, 2, 3, 4),
    12: (4,), 13: (4,), 14: (2, 3, 4), 15: (1, 2, 3),
    16: (1, 2, 3, 4), 17: (1, 2, 3),
}
names = {
    (3, 2): "02-normalize.sh", (3, 4): "04-render.sh", (4, 1): "issues.csv",
    (9, 2): "request.json", (9, 4): "prompt.json", (11, 1): "events.py",
    (11, 2): "report.py", (11, 3): "summary.py", (11, 4): "test_report.py",
    (15, 4): "optional-live-judge.py.txt", (19, 1): "demo-jobs.json",
}


def pack(lessons):
    data = BytesIO()
    with ZipFile(data, "w") as archive:
        def write(path, text):
            if path.endswith(".json"):
                json.loads(text)
            if path.endswith(".py"):
                compile(text, path, "exec")
            member = ZipInfo("Blueprint-labs/" + path)
            member.compress_type = ZIP_DEFLATED
            member.external_attr = 0o100644 << 16
            archive.writestr(member, text.rstrip() + "\n")

        write("Start here.txt", """AI Tester Blueprint 3.x · Classroom lab files

Choose the numbered folder matching the course book. Read its Worksheet.md before running anything.
Each worksheet names the starting folder and any packages or files needed. Keep your notes in a copy.
The source links open GitHub. The ZIP does not include the full project repositories.

Use sample data and a fresh virtual environment. The optional Chapter 15 model call is a text file to
keep it out of automatic test runs. It requires your own judge configuration and may incur charges.
The Job Tracker import replaces the current board. Use only an empty disposable browser profile.

In Chapter 11 run python summary.py and python -m pytest -q test_report.py from the extracted 11 folder.
For the full 21-part Python book and the 12 LangGraph examples, open their workshops in the course HTML.
Chapter 18 includes a complete retry_lesson.py assembled from all four steps. Install langgraph first.
Review the answer key only after you have attempted the challenge.
""")
        for l in lessons:
            n, lab = l["id"], l["lab"]
            folder = f"{n:02}/"
            worksheet = [f"# {n:02} · {l['title']}", lab["outcome"], "## Before you start", lab["setup"],
                         "## Why it works", lab["why"]]
            key = [f"# {l['title']} · What to check"]
            for j, (title, body, example, expected) in enumerate(lab["steps"], 1):
                ext = "py" if j in python_steps.get(n, ()) else "txt"
                filename = names.get((n, j), f"step-{j:02}.{ext}")
                write(folder + filename, example)
                worksheet += [f"## {j}. {title}", body, f"Open `{filename}`.", "My prediction", "My observation"]
                key += [f"## {j}. {title}", expected]
            if n == 18:
                write(folder + "retry_lesson.py", "\n\n".join(s[2] for s in lab["steps"]))
            worksheet += ["## Independent challenge", lab["challenge"], "My solution",
                          "## Source project", f"[Open {l['title']} on GitHub]({l['folder']})"]
            key += ["## Worked solution", lab["solution"], "## Discuss", lab["teacher"]]
            write(folder + "Worksheet.md", "\n\n".join(worksheet))
            write(folder + "Answer key.md", "\n\n".join(key))
        for part, sections in (("Brief", ["facts", "work"]), ("Worked review", ["key"])):
            text = ["# " + case["title"], case["lead"]]
            for group in sections:
                for heading, body in case[group]:
                    text.extend(["## " + heading, body])
            write(f"Final project/{part}.md", "\n\n".join(text))
    return data.getvalue()
