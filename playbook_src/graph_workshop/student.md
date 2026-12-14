# LangGraph workshop · 12 Python walkthroughs

Use Python 3.12. Extract the complete ZIP, then open a terminal in the LangGraph-Chapter-18-Code folder.

For macOS or Linux, run these commands.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python classroom/01_hello.py
```

For Windows Command Prompt, run these commands.

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python classroom/01_hello.py
```

Installation requires a connection to a package source. Once installed, all 12 programs work offline without credentials. Run each classroom file independently. Compare the result with the matching text file in outputs.

Start with 00_login.py, follow the graph-building examples from 01 through 05 and try separate checkpoint histories in 06. For 07, change the scripted answer to "no". Lessons 08 and 09 use prepared model responses. Lesson 09 runs a real Python tool. In 10, change a result in the second run and compare decisions. The final lesson uses a sample ticket and simulated browser results. It creates or replaces class-report.html in the current working folder. Open that report after running classroom/11_project.py.
