# LangGraph workshop

Open [workshop.html](workshop.html) in a browser to explore the login example and 11 lessons. The diagrams, complete Python listings, saved results and ZIP are embedded. **Download code** saves the full ZIP. The **.py** button saves the displayed program.

[Student instructions](student.md) cover local Python setup. Only classroom simulations are included. No live models, credentials or browser drivers are needed.

## Rebuild or check the workshop

Run the following from this directory with Python 3.12. The builder uses the standard library and the Python playbook’s font files and licenses.

```sh
python -B build.py
```

For verification, activate a fresh virtual environment and run the following commands.

```sh
python -m pip install -r requirements.txt
python -B verify.py
```

The verification script checks the embedded ZIP, extracts its contents into a temporary directory, runs all 12 classroom programs, compares their standard output to the saved results and checks the cart report. Rebuild the parent course after updating this workshop.
