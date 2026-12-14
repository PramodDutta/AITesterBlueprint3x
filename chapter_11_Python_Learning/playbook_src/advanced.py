"""Classroom examples adapted from exercises 18–21 of Chapter 11."""


def demo(name, title, note, steps, file, source, code, support=None):
    """Keep each diagram and its runnable example together."""
    data = dict(name=name, title=title, note=note, steps=steps, file=file,
                source=source, code=code.strip() + "\n")
    if support:
        data["support"] = support
    return data


oop = [
    demo(
        "Objects", "Which person gets the message?",
        "The object and the argument play different roles.",
        [
            ["Class", "Person", "sky", "note",
             "Person defines a default name and a method called sleep."],
            ["Object", "geeta =|Person()", "model", "node",
             "Person() creates an object. The variable geeta points to it. Its name still reads None."],
            ["Method", "geeta.sleep(|\"pramod\")", "job", "play",
             "Python passes the object as self. The string goes into the parameter called name."],
            ["Output", "Sleep pramod", "pass", "check",
             "The method prints its argument. Assigning an object to geeta never sets the name attribute."],
        ],
        "18_objects.py", "120_Class.py",
        '''
class Person:
    name = None

    def sleep(self, name):
        print("I am a Method!!")
        print("Sleep", name)


geeta = Person()
print(geeta.name)
geeta.sleep("pramod")
''',
    ),
    demo(
        "Constructor", "Give each dog its own name",
        "Each call to Dog needs a name and a breed.",
        [
            ["Arguments", "chow|mastiff", "sky", "tag",
             "Dog takes two values. Python calls __init__ on the new object to store them."],
            ["First dog", "chow.name|chow", "model", "node",
             "Inside __init__, self.name belongs to the dog we just made."],
            ["Second dog", "desi.name|rancho", "job", "node",
             "The next call creates a second dog. It keeps its own name and breed."],
            ["Call bark", "chow|rancho", "pass", "play",
             "Both calls use the same method. The final Dog() in 124_DC.py raises TypeError because both arguments are missing."],
        ],
        "18_constructor.py", "124_DC.py",
        '''
class Dog:
    def __init__(self, nameGiven, breedGiven):
        self.name = nameGiven
        self.breed = breedGiven

    def bark(self):
        print("Barking! ->", self.name)


chow = Dog("chow", "mastiff")
desi = Dog("rancho", "desi")
chow.bark()
desi.bark()
''',
    ),
    demo(
        "Attributes", "Where does Python find b?",
        "An instance can have its own value for a class default.",
        [
            ["Class", "Person.b = 11", "sky", "note",
             "The class body sets b to 11. The global name a is separate."],
            ["One object", "geeta.b = 20", "job", "pencil",
             "Assigning to geeta.b creates an attribute on geeta. The class still has b equal to 11."],
            ["Read twice", "geeta → 20|amit → 11", "memory", "search",
             "Here self.b checks the object first. On amit, the lookup reaches Person.b. Both calls also read the global a."],
        ],
        "18_attributes.py", "129_Instance_Varaible.py",
        '''
a = 10


class Person:
    b = 11

    def talk(self):
        print(self.b, a)


geeta = Person()
amit = Person()
geeta.b = 20
geeta.talk()
amit.talk()
''',
    ),
    demo(
        "Encapsulation", "What changed after the deposit?",
        "A method gives us one place to check a rule.",
        [
            ["Create", "balance = 100", "sky", "node",
             "The Bank object stores a balance and a made-up account number."],
            ["Deposit", "100 + 100", "job", "pencil",
             "deposit updates the balance on the same object."],
            ["Read", "balance = 200", "pass", "check",
             "Reading the balance after the call lets a test check the change."],
            ["Ask for ID", "Not Allowed!", "fork", "flag",
             "False takes the denial branch. Double underscores change the internal attribute name. They provide no security boundary."],
        ],
        "18_bank.py", "134_Ecap_Example.py",
        '''
class Bank:
    def __init__(self, account_number, balance):
        self.balance = balance
        self.__account_number = account_number

    def deposit(self, amount):
        self.balance += amount

    def show_me_account_number(self, is_auth):
        if is_auth:
            print(self.__account_number)
        else:
            print("Not Allowed!")


icici = Bank(9876543210, 100)
icici.deposit(100)
print(icici.balance)
icici.show_me_account_number(False)
''',
    ),
    demo(
        "Inheritance", "How can LoginTest call setup?",
        "Python finds setup in the parent class.",
        [
            ["Parent", "BaseTest|setup()", "sky", "tool",
             "BaseTest stores the browser name and defines a setup method."],
            ["Child", "LoginTest|chrome", "model", "browser",
             "LoginTest inherits __init__ from BaseTest, so it accepts the browser argument."],
            ["Run", "setup()|login test", "pass", "play",
             "run_test calls self.setup() first. The printed messages simulate a browser run."],
        ],
        "18_inheritance.py", "136_REAL.py",
        '''
class BaseTest:
    def __init__(self, browser):
        self.browser = browser

    def setup(self):
        print(f"Launching {self.browser}")


class LoginTest(BaseTest):
    def run_test(self):
        self.setup()
        print("Running login test...")


t = LoginTest("chrome")
t.run_test()
''',
    ),
    demo(
        "Polymorphism", "One call, three implementations",
        "The object decides which version of run executes.",
        [
            ["BaseTest", "run()|Base", "sky", "note",
             "The loop first calls run on a BaseTest instance. It uses the method defined by BaseTest."],
            ["LoginTest", "run()|Login", "model", "browser",
             "LoginTest defines its own run method. This overrides the one it inherited."],
            ["APITest", "run()|API", "pass", "tool",
             "The loop makes exactly the same call on APITest. Its own implementation prints the API message."],
        ],
        "18_overrides.py", "142_MO.py",
        '''
class BaseTest:
    def run(self):
        print("Base test execution")


class LoginTest(BaseTest):
    def run(self):
        print("Login test execution")


class APITest(BaseTest):
    def run(self):
        print("API test execution")


for test in [BaseTest(), LoginTest(), APITest()]:
    test.run()
''',
    ),
    demo(
        "Abstraction", "What must a new animal implement?",
        "A concrete subclass supplies the required behavior.",
        [
            ["Contract", "Animal|sound()", "sky", "note",
             "ABC and @abstractmethod declare a requirement. Trying to create Animal directly raises TypeError."],
            ["Implement", "Dog|sound()", "job", "pencil",
             "Dog supplies the missing method. It inherits the initializer that stores the name."],
            ["Call", "Bark!", "pass", "play",
             "Dog can now be instantiated. Remove its sound method and put pass in the class body to see the requirement enforced."],
        ],
        "18_abstraction.py", "143_Abs.py",
        '''
from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):
    def sound(self):
        print("Bark!")


dog = Dog("PP")
dog.sound()
''',
    ),
    demo(
        "Shared count", "How many named tests did we create?",
        "A class method reads shared data. A static method needs only its inputs.",
        [
            ["Check", "is_valid()|True", "sky", "check",
             "A static method gets no automatic self or cls. Here it checks whether a name has any text after trimming spaces."],
            ["Create two", "count|0 → 1 → 2", "job", "node",
             "Each initialization adds one to the class attribute. The two objects have different names."],
            ["Ask class", "total()|2", "memory", "join",
             "The class method receives TestCounter as cls. We use count consistently to repair the counter versus count mismatch in 154_Ex.py."],
        ],
        "18_shared.py", "148_Static.py, 154_Ex.py",
        '''
class TestCounter:
    count = 0

    def __init__(self, name):
        self.name = name
        TestCounter.count += 1

    @staticmethod
    def is_valid(name):
        return bool(name.strip())

    @classmethod
    def total(cls):
        return cls.count


print(TestCounter.is_valid("Login"))
t1 = TestCounter("Login")
t2 = TestCounter("Signup")
print(TestCounter.total())
''',
    ),
    demo(
        "Exceptions", "What still runs after a division error?",
        "Change 0 to 2, then to x. Watch which branch runs each time.",
        [
            ["Convert", "10 and 0", "sky", "tag",
             "int converts each string to a number. Replacing the second input with x would raise ValueError here."],
            ["Divide", "10 / 0", "fail", "bug",
             "Division raises ZeroDivisionError. Python leaves the try block immediately."],
            ["Handle", "Div Error", "job", "split",
             "The matching except prints a message. The else block runs only when the try block completes normally."],
            ["Finish", "finally", "pass", "flag",
             "The final message appears for the zero, valid number and invalid text examples."],
        ],
        "18_exceptions.py", "165.py",
        '''
first, second = "10", "0"
try:
    a = int(first)
    b = int(second)
    c = a / b
except ValueError:
    print("Value Error")
except ZeroDivisionError:
    print("Div Error")
else:
    print(c)
finally:
    print("I will always execute!")
''',
    ),
    demo(
        "Modules", "Find a file without printing private paths",
        "The working directory is where the process is running.",
        [
            ["Import", "import os", "sky", "tool",
             "The standard library os module lets Python ask the operating system about files and directories."],
            ["Locate", "os.getcwd()", "job", "search",
             "getcwd returns the current working directory. It can differ from the folder containing the script."],
            ["Check", "is a folder?|True", "pass", "check",
             "Check the directory and its listing without showing personal filenames or the PATH variable."],
        ],
        "18_modules.py", "10_Modules/170.py",
        '''
import os

folder = os.getcwd()
print(os.path.isdir(folder))
entries = os.listdir(folder)
print(isinstance(entries, list))
''',
    ),
]


package_files = {
    "mymodule.py": 'def greet(name):\n    return "Hello " + name\n',
    "package/__init__.py": "",
    "package/util_module.py": "def blah(name):\n    print(name)\n",
    "package/util_module2.py": "def blah(name):\n    print(name)\n",
}

packages = [
    demo(
        "Import helpers", "Which helper prints its own result?",
        "blah prints a name. greet returns a string for the caller to print.",
        [
            ["Import", "package|util_module", "sky", "file",
             "Open the package folder. The empty __init__.py marks a regular package. Its util_module.py file defines blah."],
            ["Call", "blah(…)|dutta", "job", "play",
             "blah calls print itself. Wrapping this call in another print would add a line containing None."],
            ["Receive", "greet(…)|Hello pramod", "memory", "gift",
             "The sibling file mymodule.py defines greet. It returns a string, so the caller uses print to display it."],
        ],
        "19_imports.py", "170.py, mymodule.py, package/util_module.py",
        '''
from package import util_module, util_module2
import mymodule

util_module.blah("dutta")
print(mymodule.greet("pramod"))

# Both modules offer a function called blah.
# Try replacing util_module above with util_module2.
''',
        package_files,
    ),
    demo(
        "Main guard", "What runs when a file is imported?",
        "Put reusable functions above the guard and the demo call below it.",
        [
            ["Load", "mymodule|greet()", "sky", "file",
             "Importing mymodule makes its greet function available here."],
            ["Check", "__name__|__main__", "job", "search",
             "Python sets __name__ to __main__ when you run this file directly. An import normally gives it a module name instead."],
            ["Run", "Hello pramod", "pass", "play",
             "Only the direct run calls main here. Importing a helper should leave control with the caller."],
        ],
        "19_main.py", "mymodule.py, 172_Main.py, 173_Usage.py",
        '''
from mymodule import greet


def main():
    print(greet("pramod"))


if __name__ == "__main__":
    main()
''',
        {"mymodule.py": package_files["mymodule.py"]},
    ),
]

# Preserve the lab's row order and outcomes while omitting credentials.
login_rows = """id,expected_result
1,valid_login
2,invalid_password
3,valid_login
4,empty_username
5,empty_password
6,account_locked
7,valid_login
8,invalid_password
9,case_sensitive_check
10,valid_login
"""

collections_and_files = [
    demo(
        "Counting", "How often does each letter appear?",
        "The top three account for 12 of the 15 letters.",
        [
            ["Input", "abcdeabcd|abcaba", "sky", "file",
             "Counter reads the string one character at a time. Each repeated letter increments its own count."],
            ["Top three", "a → 5|b → 4, c → 3", "job", "cup",
             "most_common(3) returns pairs of letters and counts, starting with the most frequent."],
            ["All letters", "12 + 2 + 1|15", "pass", "join",
             "total includes the two d characters and the single e as well. The last line groups fruit by first letter instead of counting."],
        ],
        "20_count.py", "171.py",
        '''
from collections import Counter, defaultdict

counts = Counter("abcdeabcdabcaba")
print(counts.most_common(3))
print(counts.total())

# A new initial gets an empty list on first access.
groups = defaultdict(list)
for word in ["apple", "avocado", "banana"]:
    groups[word[0]].append(word)
print(groups["a"])
''',
    ),
    demo(
        "Read text", "Does the header count as a record?",
        "Three data rows and a header make four lines.",
        [
            ["Open", "testdata.txt", "sky", "file",
             "Start with three rows adapted from the longer file in the lab. Run from the folder that holds the sample."],
            ["Read", "4 lines", "job", "note",
             "read collects the text. splitlines separates the records. Leaving the with block closes the file."],
            ["Skip header", "3 records", "pass", "check",
             "The first line holds column names. The slice starting at index one keeps the records, including the row with a missing age."],
        ],
        "20_text.py", "177.py, testdata.txt",
        '''
try:
    with open("testdata.txt", encoding="utf-8") as file:
        lines = file.read().splitlines()
except FileNotFoundError:
    print("Check the folder and filename")
else:
    print("Header", lines[0])
    print("Records", len(lines[1:]))
    print("Last row", lines[-1])
''',
        {"testdata.txt": "id,age,city\n1,29,Mumbai\n2,34,Bangalore\n3,,Delhi\n"},
    ),
    demo(
        "Login CSV", "How many rows expect a valid login?",
        "These are expected outcomes. No login requests are sent.",
        [
            ["Input", "td.csv|10 cases", "sky", "file",
             "This copy keeps the expected outcomes and replaces the username and password columns with row IDs."],
            ["Parse", "DictReader", "job", "search",
             "DictReader uses the header to name each field. The program reads only expected_result."],
            ["Count", "valid_login|4 of 10", "pass", "check",
             "Rows 1, 3, 7 and 10 expect a valid login. The other six cases check different outcomes."],
        ],
        "20_login_csv.py", "178.py, 179.py, td.csv",
        '''
import csv
from collections import Counter

with open("td.csv", encoding="utf-8", newline="") as file:
    rows = csv.DictReader(file)
    counts = Counter(row["expected_result"] for row in rows)

print("Cases", counts.total())
print("Valid logins expected", counts["valid_login"])
print("Invalid passwords expected", counts["invalid_password"])
''',
        {"td.csv": login_rows},
    ),
]

markers = {
    "pytest.ini": """[pytest]
markers =
    reg: short regression label used by test_180
    regression: long regression label used by test_181
    smoke: quick checks
"""
}

tests = [
    demo(
        "Discovery", "Which tests will pytest run?",
        "Both tests pass. Adding -m smoke selects the second one.",
        [
            ["Discover", "test_21_…py", "sky", "search",
             "pytest collects the two test functions in this file. Running it with plain python would only define the functions."],
            ["Compare", "3 == 3|3 == 3", "job", "check",
             "Each assertion checks equality. Both are true. A marker labels a test and leaves its assertion unchanged."],
            ["Report", "2 passed", "pass", "cup",
             "Run python -m pytest -q -m smoke test_21_markers.py in the demo folder. Expect one pass and one deselection."],
        ],
        "test_21_markers.py", "test_180.py",
        '''
import pytest


@pytest.mark.reg
def test_anwser1():
    assert 3 == 3


@pytest.mark.smoke
def test_anwser2():
    assert 3 == 3
''',
        markers,
    ),
    demo(
        "Fix a failure", "Why does the original smoke test fail?",
        "Check the requirement before changing an expected result.",
        [
            ["Original", "1 − 1 == 2", "fail", "bug",
             "In test_181.py the subtraction gives 0. The assertion expects 2, so pytest reports the mismatch."],
            ["Confirm", "1 − 1 == 0", "job", "pencil",
             "For a subtraction requirement, zero is correct. This classroom copy keeps the addition check separate."],
            ["Repeat", "3 − 1 == 2", "model", "loop",
             "parametrize runs the same subtraction test with a second set of inputs. The fixture supplies the number to subtract."],
            ["Report", "3 passed", "pass", "check",
             "Two subtraction cases and one addition check pass. Try --collect-only -q to see their names without running them."],
        ],
        "test_21_math.py", "test_181.py, PyTest_Cheatsheet.md",
        '''
import pytest


@pytest.fixture
def amount():
    return 1


@pytest.mark.smoke
@pytest.mark.parametrize("start, expected", [(1, 0), (3, 2)])
def test_method2(start, expected, amount):
    assert start - amount == expected


@pytest.mark.regression
def test_login():
    assert 1 + 1 == 2
''',
        markers,
    ),
]


lessons = [
    {
        "id": "oop",
        "menu": "OOP",
        "title": "Classes and objects",
        "accent": "objects",
        "tag": "Object-oriented Python",
        "lead": "Imagine two dogs. Each has a name, and both can bark. A class describes what they have in common. Each dog you create is an object with its own data.",
        "board": "From a class to a method call",
        "hint": "Follow the object that receives the call. Then compare the two dogs in Constructor.",
        "section": "Three parts of a class",
        "points": [
            ["note", "Class", "A class defines a kind of object. Calling the class creates an instance.", "class Dog:"],
            ["tag", "Attribute", "An attribute stores a value. Each dog can have a different name.", "self.name = nameGiven"],
            ["play", "Method", "An instance method works on one object. Inside bark, self refers to the dog that received the call.", "chow.bark()"],
        ],
        "story": "The testing examples use the same pattern. LoginTest and SignupTest each hold a browser name. Both inherit setup from BaseTest. They can share setup while each defines its own test steps.",
        "focus": "What does self refer to?",
        "explain": "In the Constructor example, the calls below use the same bark method. On the first call self refers to chow. On the second it refers to desi, whose name is rancho.",
        "key": 'chow = Dog("chow", "mastiff")\ndesi = Dog("rancho", "desi")\nchow.bark()\ndesi.bark()',
        "line": "In 140_IQ.py, defining make_http_request twice in one class replaces the first definition. Use a single method with an optional argument such as auth=None to support both calls.",
        "q": "If you change chow.name to Milo, what will desi.bark() print?",
        "a": "It still prints Barking! -> rancho. The initializer stored each name on its own dog.",
        "try": "In Inheritance, add a SignupTest that inherits BaseTest. Run it with firefox. Check that setup prints Launching firefox before the signup message.",
        "demos": oop,
    },
    {
        "id": "packages",
        "menu": "Packages",
        "title": "Modules and packages",
        "accent": "packages",
        "tag": "Organize helpers",
        "lead": "A test suite often reuses the same helpers. Put a function in a Python file, then import it from the tests that need it.",
        "board": "Follow an import",
        "hint": "Look at where each helper lives and where its output appears.",
        "section": "How Python finds the function",
        "points": [
            ["file", "Module", "A Python file such as mymodule.py is a module. Drop the .py ending when importing it.", "import mymodule"],
            ["join", "Package", "This lab groups utility files inside a folder named package. The folder contains an empty __init__.py.", "from package import util_module"],
            ["edge", "Call", "A dot selects a name inside a module. Two modules can each define a function called blah.", 'util_module.blah("dutta")'],
        ],
        "story": "Keep the original 170.py and mymodule.py side by side. Place the package folder beside them, with __init__.py, util_module.py and util_module2.py inside it. Python can then find the helpers when you run 170.py.",
        "focus": "Printing and returning have different jobs",
        "explain": "blah displays its argument immediately and implicitly returns None. greet returns a string you can check in an assertion, save or print later.",
        "key": 'from mymodule import greet\n\nmessage = greet("pramod")\nassert message == "Hello pramod"\nprint(message)',
        "line": "A local file named csv.py can hide the standard library csv module. If an import surprises you, check the filename and the folder containing your script.",
        "q": "Why does print(util_module.blah(\"dutta\")) produce two lines?",
        "a": "First blah prints dutta. Then the outer print displays the return value, None.",
        "try": "Switch the call to util_module2.blah. Both helpers currently print the same text. Change the greeting in mymodule.py and predict which output line will change.",
        "demos": packages,
    },
    {
        "id": "collections-files",
        "menu": "Collections & files",
        "title": "Collections and files",
        "accent": "files",
        "tag": "Read test data",
        "lead": "How many of ten login cases expect success? Read the cases from a CSV file and count the outcomes. First, practice counting individual letters.",
        "board": "From rows to totals",
        "hint": "Watch what gets counted. Switch to Login CSV to count expected results.",
        "section": "Read, name and count",
        "points": [
            ["file", "Open a file", "A with block keeps the file open while you read. It closes the file when you leave the block.", 'open("td.csv", newline="")'],
            ["tag", "Name the fields", "DictReader takes the first row as column names. Each later row becomes a dictionary.", 'row["expected_result"]'],
            ["join", "Count outcomes", "Counter records how often each value occurs. Looking up an absent result gives zero.", 'counts["valid_login"]'],
        ],
        "story": "The login lab has four valid_login rows and two invalid_password rows. The other four cover an empty username, an empty password, a locked account and a case check. The classroom copy keeps the outcomes and omits login details.",
        "focus": "Keep related values together",
        "explain": "Counter answers how many. A defaultdict with list as its factory can also tell you which items belong to a group. The first lookup of a missing key creates an empty list.",
        "key": 'from collections import defaultdict\n\ngroups = defaultdict(list)\nfor word in ["apple", "avocado", "banana"]:\n    groups[word[0]].append(word)\nprint(groups["a"])',
        "line": "The repository file is td.csv. Labs 178 and 179 look for TD.csv, which can fail on case-sensitive systems. Check capitalization and your working directory first.",
        "q": "Would a fifth valid_login row prove that another login passed?",
        "a": "No. The file describes expected results. To measure passes, run the tests and compare each actual result with its expectation.",
        "try": "In Login CSV, calculate how many rows expect something other than valid_login. Subtract the valid count from the total and check that you get six.",
        "demos": collections_and_files,
    },
    {
        "id": "pytest",
        "menu": "pytest",
        "title": "Run tests with pytest",
        "accent": "pytest",
        "tag": "Assertions and reports",
        "lead": "A test asks whether the actual result matches the expected one. pytest finds your tests, runs them and shows which assertion failed.",
        "board": "From assertion to report",
        "hint": "Predict the result of each comparison. Then trace the failing example and its repair.",
        "section": "Your first test run",
        "points": [
            ["search", "Find tests", "From the folder containing the tests, list the cases pytest discovers before running them.", "python -m pytest --collect-only -q"],
            ["check", "Check a result", "An assertion fails when its condition is false. Read the values in the failure report before changing the code.", "assert actual == expected"],
            ["tag", "Select tests", "A marker labels a group. Use -m for a marker expression or -k for a name or keyword match.", "python -m pytest -m smoke -q"],
        ],
        "story": "Run python -m pytest -q in the original ex_21_PyTest folder. Expect three passes and one failure. In test_181.py, test_method2 compares 1 minus 1 with 2. The classroom version tests subtraction against 0 and keeps addition separate.",
        "focus": "Run one check with several inputs",
        "explain": "A fixture supplies reusable setup when a test requests it by name. In Fix a failure, amount supplies 1. The parametrize decorator gives each pair of values a separate result. A shared fixture can live in conftest.py.",
        "key": 'import pytest\n\n@pytest.mark.parametrize("n, expected", [(1, 0), (3, 2)])\ndef test_subtract(n, expected):\n    assert n - 1 == expected',
        "line": "The originals use reg and regression as distinct markers. The classroom pytest.ini registers both plus smoke. In a fresh environment install pytest with python -m pip install pytest.",
        "q": "What happens if you run only smoke tests in the original folder?",
        "a": "One passes in test_180.py and one fails in test_181.py. pytest deselects the two remaining tests, marked reg and regression.",
        "try": "In Fix a failure, add (5, 4) to the parameter list. Run python -m pytest -q test_21_math.py and look for four passes. Change 4 to 3, read the failure, then restore 4.",
        "demos": tests,
    },
]
