"""Classroom walkthroughs for the original exercises 01–11.

Each diagram follows the fixed inputs in the adjoining Python example.
Source files remain available verbatim in the original-lab viewer.
"""


def _lesson(*, exercise, **fields):
    return {**fields, "try": exercise}


def _demo(name, title, note, source, file, steps, code):
    return dict(name=name, title=title, note=note, source=source,
                file=file, steps=steps, code=code.strip() + "\n")


lessons = [
    _lesson(
        id="python-basics", menu="Python basics",
        title="Your first Python script", accent="Python script", tag="Print and comments",
        lead="A Python script is a text file of instructions. Start with a greeting, then ask Python to calculate a result and show it on screen.",
        board="From a script to the screen",
        hint="Read the lines from top to bottom. Which ones produce output?",
        section="How does print work?",
        points=[
            ["pencil", "Write text", "Quotation marks show where a string of text starts and ends.", '"Hello, The Testing Academy"'],
            ["play", "Call a function", "Parentheses call print. A comma separates one value from the next.", 'print("Amit", 123)'],
            ["note", "Leave a comment", "A # outside a string starts a note for readers. Python skips the rest of that line.", "# Explain this check"],
        ],
        story="In Lab001, one print call mixes names, numbers and True. Python displays each value as text, with a space between values by default. A call to print() with no arguments leaves a blank line.",
        focus="Control the spaces and line breaks",
        explain="sep goes between the values in a single call. end goes after the last value. A tab at the end lets the next call continue on the same line.",
        key=r'''print("Hello", "World", sep="*", end="\t")
print("Hello", "World", sep="-")''',
        line="Python distinguishes uppercase from lowercase. The built-in function is named print. Typing Print usually gives a NameError.",
        q='How will print("2 + 2") differ from print(2 + 2)?',
        a="The quoted version displays the characters 2 + 2. Without the quotes, Python adds the numbers first and prints 4.",
        exercise='In Separators, change sep="*" to sep="/" and replace the tab with a newline, written "\\n". Draw the two output lines before running it.',
        demos=[
            _demo("Hello", "What will Python print?", "Python evaluates the expression before it prints the answer.",
                  "Lab001_Hello.py, Lab002_Comment.py", "01_hello.py", [
                      ["Read", "print a|greeting", "sky", "file", "The first call displays “Hello, The Testing Academy”. The quotation marks stay in the code."],
                      ["Skip", "# A comment", "job", "note", "Python skips the comment and moves to the next instruction."],
                      ["Calculate", "2 + 2", "model", "tool", "Python adds the two integers before calling print."],
                      ["Display", "4", "pass", "check", "The result appears on a new line below the greeting."],
                  ], '''
print("Hello, The Testing Academy")
# A comment
print(2 + 2)
'''),
            _demo("Separators", "Two calls on one line", "The tab keeps both greetings on the same line.",
                  "Lab003_Print.py", "01_separators.py", [
                      ["Separate", "Hello*World*…", "sky", "join", "The first call uses a star between each pair of words. The last word is TheTestingAcademy."],
                      ["Finish", "end = tab", "job", "edge", "The first call finishes with a tab so the cursor stays on the current line."],
                      ["Continue", "Hello-World", "pass", "check", "The second call separates its two words with a hyphen, then ends the line."],
                  ], r'''
print("Hello", "World", "TheTestingAcademy", sep="*", end="\t")
print("Hello", "World", sep="-")
'''),
        ],
    ),
    _lesson(
        id="variables", menu="Keywords and names",
        title="Keywords and variables", accent="variables", tag="Identifiers and types",
        lead="A variable gives a value a name. Keywords such as class and for already have a meaning in Python. How can you tell which names are available?",
        board="Choosing a name", hint="Check the spelling first, then look for a reserved word.",
        section="Three parts of an assignment",
        points=[
            ["tag", "Identifier", "Start with a letter or underscore. Digits can come later.", "abc123"],
            ["edge", "Assignment", "Python evaluates the right side of = and binds the name on the left to the result.", "age = 98"],
            ["search", "Type", "The value has a type. Ask type() to identify an integer, string or Boolean.", "type(age)"],
        ],
        story="Imagine naming a field in a test report. The spelling class looks fine, but Python reserves that word. Use class_name instead. The names age, Age and AGE would refer to three different fields.",
        focus="Give a name a new value",
        explain="Python is dynamically typed. The second assignment changes which value age refers to. Each print shows the type of the current value.",
        key='age = 98\nprint(type(age))\nage = "Pramod"\nprint(type(age))',
        line='Lab013 raises TypeError when it adds text to an integer. Use print("PRAMOD", 10, 20) for separate values or convert the numbers to strings before joining them.',
        q="Why is 123abc invalid even though abc123 works?",
        a="A digit can appear after the first character of an identifier. Starting a name with a digit breaks the spelling rule.",
        exercise='In Names, try "_age", "for" and "first-name". Which ones pass the spelling check? Which ones are keywords?',
        demos=[
            _demo("Names", "Can I use this name?", "A useful name must pass both checks.",
                  "Lab004_Keyword.py, Lab006_Identifier.py, rules_for_identifier.md", "02_names.py", [
                      ["Try a name", '"class"', "sky", "tag", "The quotes let us inspect a candidate name without using it as a variable."],
                      ["Spelling", "isidentifier()|True", "job", "search", "The letters form a valid identifier shape."],
                      ["Keyword", "iskeyword()|True", "fail", "flag", "Python already uses class to define classes. A plain variable cannot take this name."],
                      ["Rename", "class_name", "pass", "check", "The underscore is valid and the new name is available."],
                  ], '''
import keyword

for name in ["class", "class_name", "abc123", "123abc"]:
    spelling = name.isidentifier()
    reserved = keyword.iskeyword(name)
    print(name, spelling, reserved)
'''),
            _demo("Reassignment", "One name, three types", "Each assignment replaces the previous binding.",
                  "Lab008_Dynamically_typed.py", "02_types.py", [
                      ["Integer", "age = 98", "sky", "tag", "The value 98 has type int."],
                      ["String", 'age = "Pramod"', "model", "pencil", "The same name now points to a string. Its type is str."],
                      ["Boolean", "age = True", "pass", "check", "The final value is True, whose type is bool."],
                  ], '''
age = 98
print(type(age))
age = "Pramod"
print(type(age))
age = True
print(type(age))
'''),
        ],
    ),
    _lesson(
        id="literals", menu="Literals and text",
        title="Literals and strings", accent="strings", tag="Values in code",
        lead='A literal is a value written directly in a program. The number 65 and the text "65" look similar on screen. Python treats them differently.',
        board="Which value survives?", hint="Watch what happens when an expression has no assignment.",
        section="How do you recognize a value?",
        points=[
            ["node", "Numbers", "Use an integer for a count and a float for a decimal measurement.", "age = 65\ngst = 18.45"],
            ["file", "Strings", "Single or double quotes enclose text. Use len to count the characters.", 'len("Pramod")  # 6'],
            ["flag", "Booleans", "True and False record yes or no answers. Each starts with a capital letter.", "passed = True"],
        ],
        story="In Lab016, age + 1 calculates a new value, but the script never saves it. The name age still refers to 65. The same idea explains why calling name.upper() leaves the original spelling untouched.",
        focus="Read numbers in other bases",
        explain="Prefixes tell Python how to read digits. The prefixes 0b, 0o and 0x mean base 2, 8 and 16. Printing an integer normally shows base 10.",
        key="print(0b1010)  # 10\nprint(0o130)   # 88\nprint(0x12c)   # 300",
        line='In Lab028, the r before a quoted path preserves backslashes. In ordinary text, "\\n" becomes a line break. Triple quotes create a string that can span lines.',
        q='After name = "Pramod" and name.upper(), what does print(name) display?',
        a='Pramod. The method returns a new string. Save it with name = name.upper() to keep PRAMOD.',
        exercise="In Age, replace age + 1 with age = age + 1 and rerun it. In Text, print the length of the full name, including the space.",
        demos=[
            _demo("Age", "Did the age change?", "A calculated value needs a name if you want to reuse it.",
                  "Lab016_Literals.py", "03_age.py", [
                      ["Start", "age = 20", "sky", "tag", "The name age first refers to the integer 20."],
                      ["Replace", "age = 65", "model", "pencil", "The second assignment replaces the previous value."],
                      ["Calculate", "65 + 1 = 66", "job", "tool", "The expression produces 66. This script discards the result."],
                      ["Print", "65", "pass", "check", "The last assignment to age still holds."],
                  ], '''
age = 20
age = 65
age + 1
print(age)
'''),
            _demo("Text", "Build a full name", "The space counts as one character.",
                  "Lab023_Strings.py, Lab025_Strings.py", "03_full_name.py", [
                      ["First name", "Pramod|6 letters", "sky", "tag", "len counts the six letters of the first name."],
                      ["Uppercase", "PRAMOD", "job", "pencil", "upper returns a new string for display."],
                      ["Join", "Pramod Dutta", "pass", "join", "The original first name, a space and the last name form the full name."],
                  ], '''
first_name = "Pramod"
last_name = "Dutta"
print(len(first_name))
print(first_name.upper())
full_name = first_name + " " + last_name
print(full_name)
'''),
            _demo("Three numbers", "Solve the three-input task", "Convert the three text values before doing arithmetic.",
                  "Lab022_User_Input_Sum_Of_Two_numbers.py, Lab029_Task1.py", "03_three_numbers.py", [
                      ["Input", '"12", "3", "2"', "sky", "file", "These editable strings stand in for three answers typed at input prompts."],
                      ["Convert", "12, 3, 2", "model", "tool", "int makes each answer a whole number."],
                      ["Add or take", "17 and 7", "job", "split", "Adding the values gives 17. Subtracting 3 and then 2 from 12 gives 7."],
                      ["Two results", "× gives 72|÷ gives 2.0", "pass", "check", "The product is 72. Dividing 12 by 3 and then by 2 gives 2.0."],
                  ], '''
a = int("12")
b = int("3")
c = int("2")
print(a + b + c)
print(a - b - c)
print(a * b * c)
print(a / b / c)
'''),
        ],
    ),
    _lesson(
        id="operators", menu="Operators",
        title="Calculate and compare", accent="compare", tag="Operators",
        lead="An operator tells Python how to use values. A tester can count complete batches with division or combine two conditions into one check.",
        board="Divide a test run into batches", hint="How many pairs can you make from 15 tests?",
        section="Three types of operator",
        points=[
            ["tool", "Arithmetic", "Use * for multiplication, ** for a power and / for division.", "2 ** 3  # 8"],
            ["search", "Comparison", "Use == to test equality and != to check whether values differ.", "10 != 20  # True"],
            ["join", "Logic", "For Boolean checks, and requires both to pass. With or, one success is enough.", "5 > 0 and 10 > 0"],
        ],
        story="Lab030 asks for the quotient and remainder of 15 divided by 2. Seven complete pairs account for 14 tests. One test remains. Check the answer by multiplying the number of pairs by two and adding the leftover test.",
        focus="Check a result in one expression",
        explain="The in operator checks membership. A conditional expression chooses one of two values based on the answer.",
        key='fruit = "apple"\nprint("found" if "a" in fruit else "missing")\nprint("b" not in fruit)  # True',
        line="Some comments in Lab031 swap quotient and remainder. For positive integers, // counts whole groups and % counts what remains.",
        q="What does divmod(5, 2) return in Lab040?",
        a="The pair (2, 1). Two complete pairs use four items, leaving one.",
        exercise="In Pairs, try 16 and then 17 tests. Check that groups * size + left equals the original total each time.",
        demos=[
            _demo("Pairs", "How many pairs fit?", "Seven pairs plus one leftover make fifteen.",
                  "Lab030_Task2.py, Lab040_Operators_P9.py", "04_pairs.py", [
                      ["Start", "15 tests|2 per pair", "sky", "file", "Take 15 tests and group them two at a time."],
                      ["Quotient", "15 // 2 = 7", "job", "split", "Seven groups fit completely."],
                      ["Remainder", "15 % 2 = 1", "model", "node", "One test remains after filling the groups."],
                      ["Check", "7 × 2 + 1 = 15", "pass", "check", "Recover the original number to verify both parts."],
                  ], '''
total, size = 15, 2
groups, left = divmod(total, size)
print(groups)
print(left)
print(groups * size + left == total)
'''),
            _demo("Logic", "Combine two checks", "Either condition can make the or expression true.",
                  "Lab033_Logic_Operator.py", "04_logic.py", [
                      ["Values", "a = 5, b = 10", "sky", "file", "Both inputs are positive."],
                      ["Both", "True and True|True", "job", "join", "Both positive checks pass."],
                      ["Either", "True or False|True", "model", "split", "The first condition is true, so or can skip checking b."],
                      ["Reverse", "not True|False", "pass", "check", "The final expression reverses the result of a > 0."],
                  ], '''
a, b = 5, 10
print(a > 0 and b > 0)
print(a > 0 or b < 0)
print(not (a > 0))
'''),
        ],
    ),
    _lesson(
        id="conditions", menu="Conditions",
        title="Decisions with if", accent="if", tag="Branches and boundaries",
        lead="A condition asks a yes-or-no question. Python runs the first matching branch of an if, elif, else chain. The order of those questions matters.",
        board="Test the age boundary", hint="Try the exact cutoff before testing either side.",
        section="Read one branch at a time",
        points=[
            ["search", "if", "Test the first condition. Indent the instructions it controls.", "if age <= 0 or age > 130:"],
            ["split", "elif", "Try a second question only when earlier conditions failed.", "elif age >= 21:"],
            ["flag", "else", "Handle all the values that remain.", "else:"],
        ],
        story="The original club example checks ages against 21. The optimized version also rejects ages outside 1 through 130. Rejecting invalid values first prevents 131 from being accepted merely because it is above the cutoff.",
        focus="Use a second condition for even and odd",
        explain="In Lab044 a negative number gets a separate message. For the remaining numbers a remainder of zero means even. This includes zero itself.",
        key='num = 0\nif num < 0:\n    print("Negative Number!")\nelif num % 2 == 0:\n    print("Even")\nelse:\n    print("Odd")',
        line="A second independent if starts a new decision. Use elif when only one choice should run.",
        q="Which ages would test the lower bound, the club cutoff and the upper bound?",
        a="Try 0 and 1, then 20 and 21, then 130 and 131. Each pair crosses a boundary where the expected message changes.",
        exercise="In Largest, change the inputs to 12, 12, 11. Predict which branch wins the tie. Check the printed number against max(a, b, c).",
        demos=[
            _demo("Age check", "What happens at age 21?", "Check the valid range before the cutoff.",
                  "Lab043_IF_Condition_Optimized.py", "05_age_check.py", [
                      ["Input", "age = 21", "sky", "tag", "Start exactly at the example’s club cutoff."],
                      ["Valid range", "1 through 130|valid", "job", "search", "Neither invalid condition holds. Continue to the next branch."],
                      ["Cutoff", "21 >= 21|True", "model", "split", "The comparison includes equality."],
                      ["Decision", "Yes, can|go club", "pass", "check", "Python prints the positive answer and skips else."],
                  ], '''
age = 21
if age <= 0 or age > 130:
    print("Enter a valid age")
elif age >= 21:
    print("Yes, can go club")
else:
    print("No, can't go club")
'''),
            _demo("Largest", "Compare three numbers", "The first matching branch decides the result.",
                  "Lab046_if_else_elif.py", "05_largest.py", [
                      ["Input", "10, 12, 11", "sky", "file", "Store the three numbers in a, b and c."],
                      ["Check a", "10 >= 12|False", "fail", "search", "The first number loses to the second. Skip the first print."],
                      ["Check b", "12 >= 11|12 >= 10", "model", "join", "Both comparisons succeed because 12 exceeds 11 and 10."],
                      ["Largest", "12", "pass", "check", "The elif branch prints 12."],
                  ], '''
a, b, c = 10, 12, 11
if a >= b and a >= c:
    print(a)
elif b >= c and b >= a:
    print(b)
else:
    print(c)
'''),
        ],
    ),
    _lesson(
        id="match-case", menu="Match and case",
        title="Choose with match", accent="match", tag="Pattern matching",
        lead="A test menu offers API, UI, Performance and Security. Use match to compare the selection with a series of cases and run the first one that fits.",
        board="Route a test request", hint="Follow UI through the menu and see where Python stops.",
        section="Build a menu",
        points=[
            ["tag", "Choose a value", "The subject is the value after match. Here it holds the selection.", "match test_type:"],
            ["search", "Match a literal", "Quote a string so that Python compares it with the selection.", 'case "UI":'],
            ["flag", "Catch the rest", "Place the wildcard last. It accepts any remaining selection.", "case _:"],
        ],
        story="In LabSwitch02, choosing UI prints a message about a Selenium test. The menu only announces the choice. It can be tested without a browser or a live service.",
        focus="Check the input type",
        explain="LabSwitch01 uses integer cases for weekdays. input() returns text. Convert numeric text before matching it against a number.",
        key='day = int("2")\nmatch day:\n    case 2:\n        print("Tuesday")\n    case _:\n        print("Other day")',
        line='Pattern matching needs Python 3.10 or later. An unquoted name such as case UI captures a value. Put quotes around "UI" to check for that exact text.',
        q='What will the menu do if a student enters "ui" instead of "UI"?',
        a='Matching strings is case-sensitive. The lowercase input reaches the wildcard and prints "Invalid Type."',
        exercise='In Test menu, add a case for "Mobile" before the wildcard. Try "Mobile", then try "Desktop" to confirm that the fallback still works.',
        demos=[
            _demo("Test menu", "Which test was selected?", "Only the first matching case runs.",
                  "LabSwitch02.py", "06_test_menu.py", [
                      ["Selection", '"UI"', "sky", "browser", "The selection is the two-letter string UI."],
                      ["First case", '"API"|no match', "job", "search", "API is a different string. Move down the menu."],
                      ["Next case", '"UI"|match', "model", "check", "This case matches the selection exactly."],
                      ["Message", "Selenium|Testcase", "pass", "flag", "Print the Selenium message and leave the match block."],
                  ], '''
test_type = "UI"
match test_type:
    case "API":
        print("We are running a POSTMAN API Testcase.")
    case "UI":
        print("We are running a Selenium Testcase.")
    case "Performance":
        print("We are running a Performance Testcase.")
    case "Security":
        print("We are running a Security Testcase.")
    case _:
        print("Invalid Type.")
'''),
            _demo("Weekdays", "What if there is no match?", "The wildcard handles all remaining values.",
                  "LabSwitch01.py", "06_weekdays.py", [
                      ["Input", "day = 8", "sky", "tag", "This menu numbers the days from 1 to 7."],
                      ["Compare", "1 through 7|no match", "job", "search", "Eight matches none of the seven weekday cases."],
                      ["Fallback", "Invalid input", "fail", "flag", "The final wildcard catches the value 8."],
                  ], '''
day = 8
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid input")
'''),
        ],
    ),
    _lesson(
        id="loops", menu="Loops",
        title="Repeat with loops", accent="loops", tag="For and while",
        lead="Imagine repeating a check for five test IDs. Write the action once, then let a loop supply a different ID each time.",
        board="Run five test cases", hint="Count the IDs between the starting value and the stopping point.",
        section="What controls repetition?",
        points=[
            ["loop", "for", "Take one item at a time from a sequence such as a range.", "for i in range(1, 6):"],
            ["search", "while", "Repeat while a condition holds. Change the counter so the loop can finish.", "while count < 5:"],
            ["pause", "break and continue", "break exits the loop. continue skips the rest of the current turn and tries the next one.", "if i == 5:\n    break"],
        ],
        story="For IDs 1 through 5, use range(1, 6). Python includes the first number and excludes the stop value. A while loop starting at 0 and stopping before 5 also runs five times, but its final printed number is 4.",
        focus="Skip even numbers",
        explain="In Lab059 a remainder of zero marks an even number. continue skips its print call. The odd numbers reach print.",
        key="for number in range(10):\n    if number % 2 == 0:\n        continue\n    print(number)  # 1, 3, 5, 7, 9",
        line="pass is an empty instruction. Replacing continue with pass here lets even numbers reach print as well.",
        q="Lab055 prints i before checking whether i equals 5. Will 5 appear?",
        a="Yes. The output runs from 0 through 5. Moving the break check above print would leave 4 as the last number.",
        exercise="Change the first range to range(1, 10, 2). Predict the five IDs. Then add a break immediately after printing ID 5.",
        demos=[
            _demo("Test IDs", "Where does range stop?", "The stop value is excluded.",
                  "Lab050_For_Looops.py", "07_test_ids.py", [
                      ["Plan", "range(1, 6)", "sky", "file", "Start at 1 and stop before 6."],
                      ["First run", "test_id = 1", "job", "play", "Use the first ID in the print call."],
                      ["Repeat", "2, 3, 4, 5", "model", "loop", "The loop runs once for each remaining ID."],
                      ["Finish", "5 runs", "pass", "flag", "The range has no 6 to offer. The loop ends."],
                  ], '''
for test_id in range(1, 6):
    print("Running the test case : ", test_id)
'''),
            _demo("While", "Follow the counter", "The final counter value is 5. The last printed value is 4.",
                  "Lab051_For_While.py", "07_while.py", [
                      ["Initialize", "count = 0", "sky", "node", "Set the starting value once, before the loop."],
                      ["Check", "0 < 5|True", "job", "search", "The first condition succeeds. Print 0."],
                      ["Update", "count += 1", "model", "loop", "Add one and check again. The next four prints show 1, 2, 3 and 4."],
                      ["Stop", "5 < 5|False", "pass", "flag", "The condition is false, so the body no longer runs."],
                  ], '''
count = 0
while count < 5:
    print("Count is:", count)
    count += 1
'''),
            _demo("Break", "Stop after printing five", "The print runs before the stopping check.",
                  "Lab055_For_Break.py", "07_break.py", [
                      ["Start", "0, 1, 2, 3, 4", "sky", "loop", "For each of these numbers the break condition is false."],
                      ["Print", "5", "job", "pencil", "The next turn displays 5 before comparing it."],
                      ["Exit", "break", "pass", "pause", "The condition is true. Values 6 through 9 are never printed."],
                  ], '''
for i in range(10):
    print(i)
    if i == 5:
        break
'''),
        ],
    ),
    _lesson(
        id="functions", menu="Functions",
        title="Reuse a function", accent="function", tag="Parameters and return values",
        lead="A function gives a group of steps a name. Define how to add two numbers once, then call the function with different numbers whenever you need a sum.",
        board="Follow a function call", hint="Follow the arguments into the function and the answer back to the caller.",
        section="Define, call and return",
        points=[
            ["pencil", "Define", "The names a and b in the definition are parameters. The indented lines form the body.", "def sum_of_two(a, b):"],
            ["play", "Call", "The values 4 and 5 in the call are arguments. Python assigns them to a and b.", "sum_of_two(4, 5)"],
            ["edge", "Return", "return ends this call and sends the result back. The caller can save it.", "return a + b"],
        ],
        story="A greeting can simply print a name. A calculation usually needs to give a value back so another line can check it. Lab066 even returns three answers together as a tuple, then assigns a separate name to each answer.",
        focus="Supply a default or name the argument",
        explain="Python uses the default when the caller omits a value. A keyword argument names the parameter explicitly.",
        key='def greet(name="QA"):\n    print("Hi,", name)\n\ngreet()               # Hi, QA\ngreet(name="Pramod")  # Hi, Pramod',
        line="A function that reaches the end without an explicit return gives the caller None. A printed greeting is still visible on screen.",
        q="What will result contain if sum_of_two only calls print(a + b) inside the function?",
        a="The function displays 9 but returns None. A separate print(result) then displays None.",
        exercise="In Three results, swap 3 and 4. Predict which answer changes sign. In Toppings, try calling make_pizza() with no toppings.",
        demos=[
            _demo("Sum", "Where does 9 go?", "return gives a value back to the caller.",
                  "Lab064_Type3_Function_return.py", "08_sum.py", [
                      ["Call", "sum_of_two|4, 5", "sky", "play", "The call supplies two arguments."],
                      ["Parameters", "a = 4, b = 5", "job", "tag", "Python binds each value to its parameter for this call."],
                      ["Body", "return 4 + 5", "model", "tool", "Compute the sum and send it back."],
                      ["Caller", "result = 9", "pass", "check", "The next line prints the stored result."],
                  ], '''
def sum_of_two(a, b):
    return a + b


result = sum_of_two(4, 5)
print(result)
'''),
            _demo("Three results", "Unpack a return value", "Three names receive three answers in order.",
                  "Lab066_Functions_Return_Multiple_Values.py", "08_operations.py", [
                      ["Arguments", "3 and 4", "sky", "play", "The function takes two numbers."],
                      ["Calculate", "3 + 4, 3 - 4|3 × 4", "job", "tool", "Calculate the sum, difference and product."],
                      ["Return", "(7, -1, 12)", "model", "join", "The commas group the answers into one tuple."],
                      ["Unpack", "7 then -1|then 12", "pass", "split", "The caller gives each answer its own name and prints it."],
                  ], '''
def math_operations(a, b):
    return a + b, a - b, a * b


total, difference, product = math_operations(3, 4)
print(total)
print(difference)
print(product)
'''),
            _demo("Toppings", "Accept a varying number of arguments", "The star gathers positional arguments into a tuple.",
                  "Lab073_Real_Args.py", "08_toppings.py", [
                      ["Order", "cheese, corn", "sky", "file", "The first call supplies two toppings."],
                      ["Gather", "*toppings", "job", "join", "The function receives a tuple and prints both items."],
                      ["Next order", "('tomato',)", "pass", "check", "One argument gives a one-item tuple. The comma identifies it as a tuple."],
                  ], '''
def make_pizza(*toppings):
    print(toppings)


make_pizza("cheese", "corn")
make_pizza("tomato")
'''),
        ],
    ),
    _lesson(
        id="scope", menu="Function scope",
        title="Where names are visible", accent="names", tag="Scope",
        lead="Scope tells you where a name can be used. Two functions can each have their own variable called var1 and hold different values.",
        board="Look up a name", hint="Decide which names belong to the module and which belong to the function.",
        section="Where does Python look?",
        points=[
            ["node", "Local", "A name assigned inside a function usually belongs to that call.", "pb_a = 10"],
            ["search", "Enclosing", "A nested function can read a name from a function around it.", "print(var1)"],
            ["file", "Global", "A top-level name belongs to the module. Its functions can read it.", "pb_global_b = 12"],
        ],
        story="For ordinary function code, Python searches local names, enclosing function scopes, the module and finally built-ins. Lab078 shows a nested function reading 30 from its parent. A sibling assigns its own var1 and reads 100.",
        focus="Watch a local name hide a global one",
        explain="The assignment inside home creates a local name. When home finishes, the module still has its original value.",
        key='public_toilet = "PB"\n\ndef home():\n    public_toilet = "LPB"\n    print(public_toilet)\n\nhome()                # LPB\nprint(public_toilet)  # PB',
        line="Python treats a name assigned anywhere in a function as local unless declared global or nonlocal. Reading that local before assigning it raises UnboundLocalError.",
        q="Can the second inner function in Lab078 read var2 from the first inner function?",
        a="No. var2 belongs to a sibling call. Pass it as an argument or return it to the outer function so the outer function can share it.",
        exercise="In Nested, change the outer var1 from 30 to 50. Predict all three output lines. Which line still shows 100?",
        demos=[
            _demo("Local and global", "Which names can the function read?", "A function can read a module variable.",
                  "Lab075_Local_Variable.py", "09_scope.py", [
                      ["Module", "pb_global_b|12", "sky", "file", "The module prints its global value first."],
                      ["Enter", "my_function()", "job", "play", "Calling the function creates a local scope."],
                      ["Local", "pb_a = 10", "model", "tag", "The first print inside the function finds the local value 10."],
                      ["Global", "12", "pass", "check", "The second print looks up pb_global_b in the module."],
                  ], '''
pb_global_b = 12


def my_function():
    pb_a = 10
    print(pb_a)
    print(pb_global_b)


print(pb_global_b)
my_function()
'''),
            _demo("Nested", "Two functions, one spelling", "The inner assignment leaves the outer value intact.",
                  "Lab078_Inner_Functions.py", "09_nested.py", [
                      ["Outer", "var1 = 30", "sky", "node", "The outer call defines a name and two inner functions."],
                      ["First inner", "reads 30", "job", "search", "The first inner function uses var1 from the enclosing function."],
                      ["Second inner", "var1 = 100", "model", "pencil", "The second inner function creates a local name of its own and prints 100."],
                      ["Back outside", "still 30", "pass", "check", "An extra print in the outer function confirms that its value is unchanged."],
                  ], '''
def outer_function():
    var1 = 30

    def inner_function():
        print(var1)

    def inner_function2():
        var1 = 100
        print(var1)

    inner_function()
    inner_function2()
    print(var1)


outer_function()
'''),
        ],
    ),
    _lesson(
        id="decorators", menu="Decorators",
        title="Wrap a test with decorators", accent="decorators", tag="Reusable setup and cleanup",
        lead="A decorator receives a function and returns a replacement. A wrapper can start a browser, run a UI test and close the browser every time you call the test.",
        board="Before and after a UI test", hint="Follow the calls. The example prints browser actions so no driver is needed.",
        section="What does the wrapper do?",
        points=[
            ["browser", "Before", "Run the setup each time the wrapped test is called.", 'print("Start the Browser")'],
            ["play", "During", "Call the original function and pass its result back. The stars forward positional and named arguments.", "return func(*args, **kwargs)"],
            ["check", "After", "A finally block runs cleanup even when the test raises an exception.", 'print("Quit the Browser")'],
        ],
        story="Lab081 calls start, test_ui and end separately. The UI wrapper example combines that order with Lab080. When Python defines the decorated test, it saves the wrapper under the name test_ui. Calling test_ui() later runs the whole sequence.",
        focus="Read the @ as an assignment",
        explain="Start with an ordinary function and pass it to the decorator. Writing @before_after_ui_test above the definition does this assignment for you.",
        key='def test_ui():\n    print("I will Test the UI")\n\ntest_ui = before_after_ui_test(test_ui)\ntest_ui()',
        line="Lab079 puts the return inside the inner function, so the decorator returns None. Lab080 calls wrapper() while defining the test. Return wrapper from the outer function to keep it callable.",
        q="If decorator1 appears above decorator2, which wrapper prints first when you call say_hello()?",
        a="Decorator 1 prints first. Python builds decorator1(decorator2(say_hello)), so calling the result enters the outer wrapper first.",
        exercise='In UI wrapper, replace return "PASS" with raise ValueError("demo"). Predict whether the browser cleanup message will still appear.',
        demos=[
            _demo("UI wrapper", "What happens when the test runs?", "The wrapper returns the test result after cleanup.",
                  "Lab080_Decor.py, Lab081.py", "10_ui_wrapper.py", [
                      ["Decorate", "return wrapper", "sky", "gift", "Save the wrapper for later. The browser has not started yet."],
                      ["Setup", "Start the|Browser", "job", "browser", "The explicit test_ui() call enters the wrapper and starts setup."],
                      ["Test", "I will Test|the UI", "model", "play", "The original test runs and returns the string PASS."],
                      ["Cleanup", "Quit the|Browser", "pass", "check", "The finally block runs before PASS reaches the caller and gets printed."],
                  ], '''
def before_after_ui_test(func):
    def wrapper(*args, **kwargs):
        print("Start the Browser")
        try:
            return func(*args, **kwargs)
        finally:
            print("Quit the Browser")
    return wrapper


@before_after_ui_test
def test_ui():
    print("I will Test the UI")
    return "PASS"


print(test_ui())
'''),
            _demo("Stacked", "Which wrapper runs first?", "Build from the bottom up. Call from the outside in.",
                  "Lab083.py", "10_stacked.py", [
                      ["Outer", "Decorator 1", "sky", "gift", "The call enters the top decorator’s wrapper first."],
                      ["Inner", "Decorator 2", "model", "gift", "The first wrapper calls the second one."],
                      ["Original", "Hello!", "pass", "check", "The second wrapper calls the original greeting."],
                  ], '''
def decorator1(func):
    def wrapper():
        print("Decorator 1")
        return func()
    return wrapper

def decorator2(func):
    def wrapper():
        print("Decorator 2")
        return func()
    return wrapper

@decorator1
@decorator2
def say_hello():
    print("Hello!")

say_hello()
'''),
        ],
    ),
    _lesson(
        id="type-conversion", menu="Type conversion",
        title="Convert text to numbers", accent="numbers", tag="Type conversion",
        lead='A form returns the text "10". To add five tests to that count, convert the text to an integer first. Otherwise a pair of strings joins into "105".',
        board="From text to an integer", hint="Look at the type before and after the conversion.",
        section="Choose a conversion",
        points=[
            ["tool", "Whole numbers", "Use int to convert whole-number text into a test count.", 'int("10")  # 10'],
            ["node", "Decimal values", "Use float to read a measurement with a decimal point.", 'float("3.14")  # 3.14'],
            ["tag", "Text", "Use str to turn a number into characters that can join a label.", '"Hello" + str(15)'],
        ],
        story="Lab087 shows the value before and after conversion with type(). Printing the value alone would display 10 both times. The type tells you what the next operation will do.",
        focus="Fix the addition in Lab013",
        explain="Convert each number separately to join digits. Add the numbers first and convert their sum to print a total.",
        key='print("PRAMOD" + str(10) + str(20))  # PRAMOD1020\nprint("PRAMOD" + str(10 + 20))       # PRAMOD30',
        line='bool("False") is True because the string contains characters. To interpret a true/false field, check its allowed text values explicitly.',
        q='What happens when int receives "10.5" as text?',
        a='It raises ValueError because the string is not a whole-number spelling. float("10.5") reads the decimal value.',
        exercise='In Add or join, change the input to "007". Compare the original spelling with str(int(a)). Which version would you keep for a test ID?',
        demos=[
            _demo("Convert", "Did the type change?", "The digits look the same, but their type changes.",
                  "Lab087_Type_Conversion.py", "11_convert.py", [
                      ["Before", 'a = "10"|str', "sky", "tag", "Quotation marks create a string. The first type check displays str."],
                      ["Convert", "int(a)", "job", "tool", "Read the digits as a base-ten number."],
                      ["After", "a = 10|int", "pass", "check", "Assign the result back to a. The second type check displays int."],
                  ], '''
a = "10"
print(type(a))
a = int(a)
print(type(a))
'''),
            _demo("Add or join", "Why do the same digits give two answers?", "The operand types determine what + does.",
                  "Lab087_Type_Conversion.py, Lab015_IQ.py", "11_add_or_join.py", [
                      ["Input", 'a = "10"', "sky", "file", "Keep the original text so we can compare both operations."],
                      ["Join text", '"10" + "5"|"105"', "model", "join", "Adding strings puts the characters side by side."],
                      ["Add numbers", "10 + 5|15", "job", "tool", "Convert the first value to int and add the integer 5."],
                      ["Label", "Hello15", "pass", "tag", "Use str to put the result next to the greeting."],
                  ], '''
a = "10"
print(a + "5")
total = int(a) + 5
print(total)
print("Hello" + str(total))
'''),
        ],
    ),
]
