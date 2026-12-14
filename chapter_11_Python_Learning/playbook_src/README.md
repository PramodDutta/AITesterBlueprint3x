# Build the Chapter 11 playbook

Student files live in [playbook](../playbook/). The downloadable `index.html` includes the full lesson library, classroom code, outputs, diagrams, fonts and lab ZIP. Individual pages link to their neighbours by filename. The browser editor fetches [Pyodide](https://pyodide.org/en/stable/usage/webworker.html) 0.27.7 and, for the last lesson, pytest from jsDelivr when a student chooses Run. The worker starts fresh for each run. The ZIP lets students work locally without the browser runtime.

## Rebuild

Use a trusted Git checkout and Python 3.12. The build runs the tracked exercises and classroom examples as local programs. Review changes to those files before running it. The examples use temporary folders, fixed sample inputs and a small environment with dummy credentials. These steps isolate course data but do not sandbox arbitrary code.

Run from this folder on macOS or Linux.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python build.py
python verify.py
```

Use `python build.py --html-only` to skip PDF export, or `python build.py --pdf-only` to reprint an existing index. The print layout fits A4 sheets and rejects overflowing content. `python verify.py --online` also runs every classroom example in the browser and compares it with Python 3.12. It requires access to the Pyodide CDN. After any change to the combined HTML, [rebuild the course book](../../playbook_src/README.md) so it embeds the same file.

## Edit

- `foundations.py` covers lessons 01–11. `collections_lessons.py` holds the overview project and 12–17. `advanced.py` covers 18–21, including all ten OOP topics.
- Each demo defines a file, Python code, original lab references and the illustrated steps. Optional `support` files go into the same classroom folder and the browser’s temporary filesystem.
- `labs.py` uses tracked Python files under `ex_*` and an explicit list of supporting files. It verifies expected errors, the original pytest outcome and all the classroom examples. The original ZIP entries preserve source bytes. The viewer normalizes variable timings and machine-specific paths.
- Edit `guide.html`, `art.js`, `app.js` and `worker.js` for the interactive edition. The `print_book` files prepare the print edition, bookmarks and contents links.
- The font files come from Fontsource. Each has its SIL Open Font License alongside it, also embedded in the HTML.
