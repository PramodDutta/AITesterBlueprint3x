# Python for testers · Chapter 11

Use Python 3.12. Open a terminal in the extracted `Python-11-Code` folder. On Windows use `py` in place of `python3`. Choose a classroom example in the HTML playbook to find its exact filename and run command.

## Classroom examples

1. Enter `cd classroom`.
2. Run `python3 00_test_report.py` to see the finished report, or begin with the first lesson.
3. Change one value and run the same command again. Compare with the saved result in `../outputs`.
4. Keep the support files in this folder. The package and file lessons read those files.
5. For lesson 21 install pytest in a virtual environment. From `classroom` run `python3 -m pytest -q`. Try `python3 -m pytest -q -m smoke` or `python3 -m pytest --collect-only -q`.

## Original examples

Return to `Python-11-Code`. The folder `chapter_11_Python_Learning` has all 185 original Python files plus the accompanying data and readings.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest requests python-dotenv pandas
python chapter_11_Python_Learning/ex_01_Python_Basics/Lab001_Hello.py
python -m pytest -q chapter_11_Python_Learning/ex_21_PyTest
```

For Windows PowerShell use `py -m venv .venv` and `.venv\Scripts\Activate.ps1` for the first two commands. After activation, use `python`. The original suite has three passing checks and one failing smoke check. Open `test_181.py` to see why. The supplied pytest.ini registers the original marker names.

Several original examples raise exceptions or ask for input. Open their Original files tab for sample inputs and explanations first. Labs 131, 132, 176, 178 and 179 use sample login data. Work in a clean environment with dummy values only. Labs 132 and 176 can print credentials. Use `missing-scheme` as the URL for the offline error path in 164. The file examples include an outdated path (174) and an uppercase TD.csv reference (178 and 179) for the lowercase td.csv file. Use the working classroom versions for a clean run.

[Chapter 11 source](https://github.com/PramodDutta/AITesterBlueprint3x/tree/main/chapter_11_Python_Learning)
