# AI Tester Blueprint 3.x teaching guide

[Download the interactive course](../AI-Tester-Blueprint-3x.html) and open it locally. The home page includes a class plan and a glossary. Chapter 11 opens the full [Python playbook](../chapter_11_Python_Learning/playbook/). Chapter 18 opens the [LangGraph workshop](graph_workshop/). The separate [80-page guide](../AI-Tester-Blueprint-3x.pdf) has linked contents, four pages per lesson and a final release review.

## Teach a class

1. Pick a chapter. Ask students to predict the outcome and use **Focus** to step through the drawing.
2. Use **Download lab files** to save [Blueprint-labs.zip](../Blueprint-labs.zip). Extract it. Open the numbered worksheet, work through the four examples and record observations before revealing each check.
3. Reproduce one symptom from **Troubleshooting**. Ask students to explain their evidence, answer the quiz and write their challenge response before checking the solution.
4. Use **Save notes** at the end of class. The export contains progress and written responses. Browser storage for local files varies, so keep a copy of the export.
5. Finish the course with the final project. Compare each release recommendation against the worked review and scoring criteria.

The lab ZIP includes answer keys. For an assessed exercise, distribute only the worksheet and the numbered example files, or the final project brief. The HTML and PDF include solutions for self-study.

Lessons, diagrams, downloads and classroom simulations work offline. The optional Python **Edit & run** button needs an internet connection to load Pyodide. To run code locally, install the packages specified in each workshop. The project links open the original repositories with their own setup instructions. Use sample data. The optional live judge example can incur charges.

## Rebuild and verify

Keep the generated [Python book](../chapter_11_Python_Learning/playbook/index.html) in place. If its source changes, [rebuild it first](../chapter_11_Python_Learning/playbook_src/). Use Python 3.12 from the repository root. The HTML and lab builders use the standard library. The PDF exporter and browser checks need Playwright, Chromium and pypdf.

```sh
python -m pip install playwright pypdf
python -m playwright install chromium
python -B playbook_src/build.py
python -B playbook_src/print_course.py
python -B playbook_src/verify.py
python -B playbook_src/package_course.py ../AI-Tester-Blueprint-3x-Student-Kit.zip
```

The course builder checks project links against tracked paths, rebuilds the LangGraph workshop and embeds both workshops plus the lab archive. The verifier checks the guided steps, quizzes, downloads, notes, project and print output in an offline browser. To run the 12 LangGraph programs against the saved outputs, follow the [separate workshop checks](graph_workshop/README.md).

## Edit the course

- `lessons.py` holds the chapter order, diagrams, project links, quizzes and source notes.
- `teach_01_06.py`, `teach_07_13.py` and `teach_14_19.py` contain the labs, troubleshooting, teaching prompts and challenges.
- `reference.py` supplies the terms, final project and grading criteria. `lab_pack.py` builds the worksheets, examples and answer keys.
- `course.html`, `course.js`, `tutorial.js` and their styles handle the interactive pages. `print.js` and `print.css` define the printable sheets.
- `graph_workshop/` contains the standalone teaching examples, expected outputs and diagrams. The books share fonts and their licenses with the Python playbook.
