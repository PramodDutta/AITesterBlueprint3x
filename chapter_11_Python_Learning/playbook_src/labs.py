"""Package the course labs and capture real runs with dummy data in a fresh directory."""
from __future__ import annotations

import io
import re
import subprocess
import sys
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHAPTER = HERE.parent
OUT = CHAPTER / "playbook"
ZIP_ROOT = "Python-11-Code"
ORIGINAL = "chapter_11_Python_Learning"
# Include the course data files by name. Never glob for .env or copy an entire project tree.
SUPPORT = {
    "ex_02_Keywords_Identifier_Variables/rules_for_identifier.md",
    "ex_18_OOPs_Python/04_Encapsulation/.env.sample",
    "ex_20_Collections_FileIO/.env.sample",
    "ex_20_Collections_FileIO/pramod.txt",
    "ex_20_Collections_FileIO/testdata.txt",
    "ex_20_Collections_FileIO/td.csv",
    "ex_21_PyTest/PyTest_Cheatsheet.md",
}
INPUTS = {
    "Lab021": "Pramod", "Lab022": "10\n20", "Lab041": "18", "Lab043": "21",
    "Lab044": "7", "Lab046": "10\n12\n11", "LabSwitch01": "3", "LabSwitch02": "API",
    "Lab060": "Pramod", "Lab068": "Pramod", "Lab094": "8\n7\n5",
    "126": "Pramod\n34\n0000000000\nTester", "127": "10\n2",
    "131": "student@example.com\ndemo", "132": "student@example.com\ndemo",
    **{str(i): "10\n2" for i in (159, 160, 161, 162, 163, 165)},
    "164": "missing-scheme",
}
# These are part of the lesson. A new or different failure should stop the build.
ERRORS = {
    "Lab013_Multiple_Prints.py": "TypeError", "Lab079_Decortors.py": "TypeError",
    "Lab099_Tuple.py": "TypeError", "124_DC.py": "TypeError",
    "154.py": "ZeroDivisionError", "155.py": "TypeError", "156.py": "ValueError",
    "157.py": "IndexError", "158.py": "SyntaxError", "167.py": "InvalidAgeException",
    "174_OS.py": "FileNotFoundError", "test_181.py": "1 failed, 1 passed",
}
NOTES = {
    "Lab013": "The first addition mixes text and an integer. Try str(10) or pass separate values to print.",
    "Lab017": "Triple quotes create a string. Use # for a comment. A leading string in a module or function can be a docstring.",
    "Lab018": "A triple-quoted string can span lines. Only # introduces a Python comment.",
    "Lab027": "A terminal may move its cursor back for a backspace. The preview spells it out as \\b.",
    "Lab029": "This file contains an exercise. Try a, b, c = 10, 5, 2 and print their sum and product.",
    "Lab030": "Try print(divmod(15, 2)). Read the quotient first and the remainder second.",
    "Lab031": "Use // for the floor quotient and % for the remainder.",
    "Lab079": "The return statement is nested in wrapper. Move it out one level and return wrapper without parentheses.",
    "Lab080": "The original calls wrapper during decoration. Return wrapper and call the decorated test explicitly.",
    "Lab082": "Allow about seven seconds for both waits. Timings and timestamps vary.",
    "Lab099": "The assignment stops the rest of this file. Convert to a list before editing or build a new tuple.",
    "116": "Only two values were supplied. zip stops after two pairs. strict=True can detect a mismatch.",
    "124": "The last Dog() call needs a name and a breed. Two earlier objects were constructed successfully.",
    "131": "This login is a local simulation. Use dummy data only.",
    "132": "Use dummy values only. The original prints the supplied password. Never do this in a real test.",
    "154_Ex": "Calling total() would look for count, while the class defines counter. Return cls.counter instead.",
    "154": "Check that the denominator is nonzero before dividing.",
    "155": "Choose numeric addition or text concatenation, then convert both operands to the same type.",
    "156": "The string is not a decimal integer. Catch ValueError or supply digits.",
    "157": "The index is out of range. For a nonempty list the final nonnegative index is len(items) - 1.",
    "158": "This file cannot be parsed. Repair the syntax before trying to catch runtime exceptions.",
    "164": "Use missing-scheme for the offline example. This exercises the error handler without contacting a server.",
    "167": "The first call raises a custom exception. Handle it before trying the next age.",
    "170": "The working directory and search path depend on your computer. The preview uses a temporary lab.",
    "174": "The old folder name is missing _FileIO. Use Path(__file__).with_name('pramod.txt') after importing Path from pathlib.",
    "175": "Start in the extracted Python-11-Code folder. This script builds a path from the current directory.",
    "176": "Use a clean environment and dummy data only. This script prints DB_PASSWORD. Never run it with real credentials.",
    "177": "This script uses a relative path. Run it inside the folder containing testdata.txt.",
    "178": "The script requests TD.csv. The tracked file is td.csv. Match its case on Linux. Use dummy records only.",
    "179": "The pandas script requests TD.csv. Use td.csv on a case-sensitive drive. The file contains dummy data.",
    "test_180": "Two passing tests. The reg and regression markers are different names.",
    "test_181": "The smoke check expects 2 but 1 - 1 is 0. Read the failed assertion, then change the expected value in your copy.",
}
SETTINGS = """[pytest]
markers =
    reg: original short regression marker
    regression: regression checks
    smoke: smoke checks
"""


def tracked_sources():
    items = subprocess.check_output(["git", "ls-files", "-z", "--", "ex_*"], cwd=CHAPTER).decode().split("\0")
    return {f: (CHAPTER / f).read_bytes() for f in sorted(items) if f.endswith(".py") or f in SUPPORT}


def save(root, name, data):
    path = root / name
    assert not Path(name).is_absolute() and ".." not in Path(name).parts
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data if isinstance(data, bytes) else data.encode())


def clean_output(s, base):
    s = s.replace(str(base), ".").replace("\b", "\\b").replace("\r", "")
    s = re.sub(r" at 0x[0-9a-fA-F]+", " at <address>", s)
    s = re.sub(r"\bin \d+\.\d+s\b", "", s)
    s = re.sub(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d(?:\.\d+)?", "<timestamp>", s)
    s = re.sub(r"\b1[67]\d{8}\.\d+", "<timestamp>", s)
    return "\n".join(line.rstrip() for line in s.strip("\n").splitlines()).rstrip()


def run(base, relative, folder="", stdin="", expected=None, test=False):
    # Do not inherit credentials, dotenv files, user pytest plugins or custom Python paths.
    env = dict(PATH="/usr/bin:/bin", HOME=str(base), PYTHONHASHSEED="0", PYTHONUTF8="1",
               PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1", PYTEST_DISABLE_PLUGIN_AUTOLOAD="1",
               USERNAME="student@example.com", PASSWORD="demo", DB_PASSWORD="demo",
               PYTHON_DOTENV_DISABLED="1", COLUMNS="80")
    args = ["-m", "pytest", "-q", "--tb=short", "-p", "no:cacheprovider"] if test else []
    if stdin:
        # Echo typed answers to reproduce a terminal transcript for students.
        args = ["-c", """
import builtins, runpy, sys
read = input
def prompt(message=""):
    answer = read(message)
    print(answer)
    return answer
builtins.input = prompt
runpy.run_path(sys.argv[1], run_name="__main__")
"""]
    cmd = [sys.executable, *args, relative]
    result = subprocess.run(cmd, input=stdin + "\n", cwd=base / folder, env=env,
                            text=True, capture_output=True, timeout=45)
    err = result.stderr.strip().splitlines()
    text = clean_output(result.stdout + ("\n" + err[-1] if err else ""), base)
    if expected:
        assert result.returncode == 1 and expected in text, (relative, expected, text)
    elif result.returncode:
        raise RuntimeError(f"{relative}\n{text}")
    if test:
        text = re.sub(r" +\[100%\]", "  [100%]", text)
        if expected:
            text = "\n".join(t for t in text.splitlines() if "assert " in t or " failed," in t)
    return text or "No console output."


def source_record(base, name):
    path = Path(name)
    i = int(path.parts[0][3:5])
    key = re.split(r"[_\.]", path.name)[0]
    if key in ("131", "132") and "04_Encapsulation" not in path.parts:
        key = path.stem
    if path.stem in ("test_180", "test_181", "154_Ex"):
        key = path.stem
    tip = NOTES.get(key, "")
    if i == 19 or (i == 21 and not path.name.startswith("test_")):
        tip = "Run 170.py to see these imports in use." if i == 19 else "Use pytest to run the two test files in this folder."
    if i == 15:
        tip = "Set order can vary. Compare the members or display them with sorted()."
    if i == 3 and key == "Lab028":
        tip = "The path is an example string. No file is opened."
    stdin = INPUTS.get(key, "")
    expected = ERRORS.get(path.name)
    if i == 20 and key in ("178", "179") and not (base / ORIGINAL / path.parent / "TD.csv").exists():
        expected = "FileNotFoundError"
    test = path.name.startswith("test_")
    folder = str(Path(ORIGINAL) / path.parent) if i == 20 and key == "177" else ""
    rel = path.name if folder else str(Path(ORIGINAL) / path)
    output = run(base, rel, folder, stdin, expected, test)
    if i == 20 and key in ("178", "179"):
        output = "Case-sensitive drive → FileNotFoundError for TD.csv.\nUse td.csv to match the course data file."
        expected = "FileNotFoundError"
    if i == 18 and key == "170":
        output = "Your OS family, working folder, directory contents and PATH are printed in that order."
    if i == 10 and key == "Lab082":
        output = re.sub(r"\d+\.\d+", "<elapsed seconds>", output)
    if key == "132":
        tip += " The preview supplies USERNAME and PASSWORD in a temporary environment."
    return dict(name=path.name, folder=path.parent.as_posix(), code=(base / ORIGINAL / path).read_text(),
                output=output, tip=tip, inputs=stdin.splitlines(), expected=bool(expected),
                path=rel, cwd=folder, test=test)


def originals(base, archive):
    src = tracked_sources()
    assert SUPPORT.issubset(src)
    for name, code in src.items():
        archive[f"{ORIGINAL}/{name}"] = code
        save(base / ORIGINAL, name, code)
    save(base, "pytest.ini", SETTINGS)
    archive["pytest.ini"] = SETTINGS
    labs = [name for name in src if name.endswith(".py")]
    groups = [[] for _ in range(22)]
    with ThreadPoolExecutor(max_workers=5) as pool:
        for r in pool.map(lambda p: source_record(base, p), labs):
            groups[int(r["folder"][3:5])].append(r)
    assert all(groups[1:]) and len(labs) == 185, "Review any new exercises"
    result = run(base, f"{ORIGINAL}/ex_21_PyTest", expected="1 failed, 3 passed", test=True)
    print(f"Verified {len(labs)} original scripts. Original pytest suite\n{result}")
    return groups


def build_labs(lessons):
    archive = {"README.md": (HERE / "lab-guide.md").read_text()}
    with tempfile.TemporaryDirectory() as location:
        base = Path(location).resolve()
        groups = originals(base, archive)
        rows = []
        for i, lesson in enumerate(lessons):
            choices = []
            for d in lesson["demos"]:
                file = d["file"]
                code = d["code"].rstrip() + "\n"
                support = d.get("support", {})
                assert "classroom/" + file not in archive, file
                with tempfile.TemporaryDirectory() as tmp:
                    work = Path(tmp).resolve()
                    for name, data in {file: code, **support}.items():
                        save(work, name, data)
                        assert archive.setdefault("classroom/" + name, data) == data, name
                    test = file.startswith("test_")
                    output = run(work, file, test=test)
                archive["outputs/" + Path(file).stem + ".txt"] = output + "\n"
                choices.append(dict(name=file, code=code, source=d["source"], output=output,
                                    path=file, cwd="classroom", test=test, support=support))
            rows.append(dict(choices=choices, originals=groups[i]))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for name, contents in sorted(archive.items()):
            info = zipfile.ZipInfo(f"{ZIP_ROOT}/{name}")
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, contents)
    print("Verified", sum(len(r["choices"]) for r in rows), "classroom scripts")
    return rows, buf.getvalue()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        originals(Path(tmp).resolve(), {})
