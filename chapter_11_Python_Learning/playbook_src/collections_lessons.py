"""Overview project and exercises 12 through 17."""

overview = {'id': 'overview',
 'menu': 'Overview',
 'title': 'Python for testers',
 'accent': 'for testers',
 'tag': 'Chapter 11 · Python playbook',
 'lead': 'How does a tester turn three lines of text into a failure report? Preview the finished program '
         'here, then start at Lesson 01 to learn each step from print to pytest.',
 'board': 'From results to a report',
 'hint': 'Follow the cart failure from the raw data to the report.',
 'section': 'Three skills we’ll practice',
 'points': [['tool',
             'Reuse a step',
             'Wrap a test with logging or timing. Use a lambda for a small calculation.',
             '@before_after'],
            ['file',
             'Organize data',
             'Choose a list, tuple, set or dictionary based on what you need to look up or change.',
             'results["cart"]'],
            ['search',
             'Find what matters',
             'Convert response times into seconds or keep only failed tests.',
             'map()  ·  filter()']],
 'story': 'Imagine receiving three lines from a test run. Each line gives you a name and a result. The '
          'team asks which test failed. Read each line, separate the two parts and keep the names marked '
          'FAIL.',
 'focus': 'Read one line together',
 'explain': 'split breaks a string at the separator. Python assigns the two pieces to name and status. A '
            'dictionary can then store the result under the test name.',
 'key': 'name, status = "cart:FAIL".split(":")\nresults = {name: status}\nprint(results["cart"])  # FAIL',
 'line': 'Pick an example on the sketch. Use Step to trace it, then compare your prediction with the '
         'code. If you’re new to Python, start with Lesson 01 and come back to this report after '
         'dictionaries.',
 'q': 'If cart passes on the next run, what should the failure list contain?',
 'a': 'An empty list, written []. All three results now say PASS, so no name satisfies the failure '
      'check.',
 'try': 'Change cart:FAIL to cart:PASS. Then add search:FAIL. Predict the list and its length before you '
        'run the file.',
 'demos': [{'name': 'Test report',
            'title': 'From test results to a report',
            'note': 'Keep the name that goes with FAIL',
            'steps': [['Raw results',
                       'login · PASS|cart · FAIL|pay · PASS',
                       'sky',
                       '',
                       'Read three lines from the test runner.'],
                      ['Look up status',
                       'status == “FAIL”',
                       'job',
                       'search',
                       'Check each status. Only cart has the value FAIL.'],
                      ['Failed tests',
                       '[ “cart” ]',
                       'pass',
                       'file',
                       'The report lists cart and counts one failure.']],
            'file': '00_test_report.py',
            'code': '# A test runner gives us three results as plain text.\n'
                    'rows = ["login:PASS", "cart:FAIL", "pay:PASS"]\n'
                    '\n'
                    '# Split each line into a test name and its status.\n'
                    'results = {}\n'
                    'for row in rows:\n'
                    '    name, status = row.split(":")\n'
                    '    results[name] = status\n'
                    '\n'
                    '# Keep the names of tests that failed.\n'
                    'failed = [name for name, status in results.items() if status == "FAIL"]\n'
                    'print("Failed tests:", failed)\n'
                    'print("Failure count:", len(failed))\n',
            'source': 'Course project · loops, filters and dictionaries'},
           {'name': 'Slow responses',
            'title': 'Check response times',
            'note': 'Exactly 1.5 seconds stays out',
            'steps': [['Milliseconds',
                       '1200, 1500, 1800',
                       'sky',
                       'file',
                       'Begin with the text values from a report.'],
                      ['Seconds',
                       '1.2, 1.5, 1.8',
                       'job',
                       'tool',
                       'Convert to numbers and divide each by 1000.'],
                      ['Over 1.5 s',
                       '[ 1.8 ]',
                       'pass',
                       'search',
                       'Keep only the value above 1.5 seconds.']],
            'file': '00_response_time.py',
            'code': '# Times arrive as text in milliseconds.\n'
                    'raw = ["1200", "1500", "1800"]\n'
                    '\n'
                    'milliseconds = list(map(int, raw))\n'
                    'seconds = list(map(lambda ms: ms / 1000, milliseconds))\n'
                    'slow = list(filter(lambda s: s > 1.5, seconds))\n'
                    '\n'
                    'print("Seconds:", seconds)\n'
                    'print("Over 1.5 seconds:", slow)\n',
            'source': 'Course project · 111_Map_IQ.py'}]}

lessons = [{'id': 'lambda',
  'menu': 'Lambda expressions',
  'title': 'Lambda expressions',
  'accent': 'Lambda',
  'tag': 'Functions',
  'lead': 'A lambda is a small function written as a single expression. Read lambda n: n * 3 as “take a '
          'number and give back three times that number.”',
  'board': 'One input, one rule',
  'hint': 'Follow the number through the expression.',
  'section': 'Read the expression from left to right',
  'points': [['file', 'Input', 'The name before the colon holds the value you pass in.', 'lambda n:'],
             ['tool',
              'Expression',
              'Python evaluates the expression after the colon using that input.',
              'n * 3'],
             ['check',
              'Result',
              'The value comes back automatically. No return statement is needed.',
              '3 × 3 → 9']],
  'story': 'A lambda and a regular function can perform the same calculation. A lambda is useful for a '
           'short rule passed directly into map, filter or sorted. A named def is easier to explain when '
           'the logic takes several steps.',
  'focus': 'Compare the two versions',
  'explain': 'Both calls produce 9. A lambda can take several inputs, too. Put their names before the '
             'colon and separate them with commas.',
  'key': 'def triple(n):\n'
         '    return n * 3\n'
         '\n'
         'print(triple(3))                  # 9\n'
         'print((lambda n: n * 3)(3))       # 9\n'
         'print((lambda a, b: a * b)(3, 4)) # 12',
  'line': 'In the Even or odd example, n % 2 gives the remainder after dividing by 2. A remainder of '
          'zero means even. Convert input text with int before doing arithmetic.',
  'q': "What changes if you pass the text '3' to triple instead of the number 3?",
  'a': "Python repeats the text three times, giving '333'. With the integer 3, multiplication gives 9.",
  'try': 'Write a lambda that takes a response time in milliseconds and returns the time in seconds. '
         'Check that 1500 becomes 1.5.',
  'demos': [{'name': 'Triple',
             'title': 'One input, one rule',
             'note': 'lambda n: n * 3',
             'steps': [['Input', 'n = 3', 'sky', 'file', 'Pass 3 into the function.'],
                       ['Expression', 'n × 3', 'job', 'tool', 'Substitute 3 for n, giving 3 times 3.'],
                       ['Return value', '9', 'pass', 'check', 'The expression returns 9 automatically.']],
             'file': '12_lambda.py',
             'code': 'def triple(number):\n'
                     '    return number * 3\n'
                     '\n'
                     '\n'
                     '# The same rule written in one expression.\n'
                     'triple_short = lambda number: number * 3\n'
                     '\n'
                     'print(triple(3))\n'
                     'print(triple_short(3))\n'
                     '\n'
                     'multiply = lambda a, b: a * b\n'
                     'total = lambda a, b, c: a + b + c\n'
                     'print(multiply(3, 4))\n'
                     'print(total(3, 4, 5))\n',
             'source': 'Lab090.py and Lab091_Lambda.py'},
            {'name': 'Even or odd',
             'title': 'Check a number',
             'note': '7 leaves a remainder of one',
             'steps': [['Input', 'n = 7', 'sky', 'file', 'Convert the second input to the integer 7.'],
                       ['Remainder', '7 % 2 = 1', 'job', 'tool', 'Dividing 7 by 2 leaves 1.'],
                       ['Return value',
                        'Odd',
                        'pass',
                        'check',
                        'The equality check is false, so the expression returns Odd.']],
             'file': '12_even_odd.py',
             'code': 'parity = lambda n: "Even" if n % 2 == 0 else "Odd"\n'
                     '\n'
                     'for raw in ["8", "7"]:\n'
                     '    number = int(raw)\n'
                     '    print(number, parity(number))\n'
                     '\n'
                     '# A lambda can also be called immediately.\n'
                     'print((lambda n: n ** 2)(5))\n',
             'source': 'Lab094_User_Input_ODD_Even.py'}]},
 {'id': 'lists',
  'menu': 'Lists',
  'title': 'Working with lists',
  'accent': 'lists',
  'tag': 'Collections',
  'lead': 'A list keeps items in order. Use it for a sequence that can grow or change, like the steps '
          'you record while reproducing a bug.',
  'board': 'Add items and make a copy',
  'hint': 'Watch which list changes when we remove Dutta.',
  'section': 'Three ways to work with a list',
  'points': [['search', 'Look up', 'Positions start at zero. Use -1 to read the last item.', 'items[0]'],
             ['pencil', 'Change', 'Replace one slot or add a new item to the end.', 'items.append(4)'],
             ['file',
              'Copy',
              'Create a second list before you remove an item.',
              'backup = items.copy()']],
  'story': 'If several tests reuse the same input list, one test can accidentally change the next test’s '
           'data. A copy gives each test its own list of items.',
  'build': [['Append one item or extend by many',
             'append adds one object. extend reads each item from the supplied collection. insert takes '
             'a position and a value.',
             'a = [1, 2]\n'
             'a.append([3, 4])  # [1, 2, [3, 4]]\n'
             'b = [1, 2]\n'
             'b.extend([3, 4])  # [1, 2, 3, 4]\n'
             'b.insert(0, 9)    # [9, 1, 2, 3, 4]'],
            ['Find and remove items',
             'index finds the first matching position. count counts matches. remove deletes the first '
             'matching value. pop removes by position and gives the item back.',
             'a = [10, 20, 30, 20]\n'
             'print(a.index(20), a.count(20))  # 1 2\n'
             'a.remove(20)\n'
             'print(a.pop())  # 20\n'
             'print(a)        # [10, 30]'],
            ['Read a nested list',
             'First choose the second row. Then take its third value. An index outside the available '
             'positions raises IndexError.',
             'matrix = [[1, 2, 3], [4, 5, 6]]\n'
             'print(matrix[1])     # [4, 5, 6]\n'
             'print(matrix[1][2])  # 6']],
  'line': 'copy() makes a shallow copy. Changing the outer list is independent, but nested objects may '
          'still be shared. range(1, 5) produces a range object. Use list(range(1, 5)) for [1, 2, 3, 4].',
  'q': 'What happens if we replace backup = items.copy() with backup = items?',
  'a': 'Both names now refer to the same list. Removing Dutta through backup removes it from items too.',
  'demos': [{'name': 'Update a list',
             'title': 'Add items and make a copy',
             'note': 'Removing a name from the copy leaves the first list alone',
             'steps': [['Start', '[1, 2, 3]', 'sky', 'file', 'The first value is at position zero.'],
                       ['Append', '[1, 2, 3, 4]', 'job', 'pencil', 'append adds one item at the end.'],
                       ['Insert',
                        '1, Dutta,|2, 3, 4',
                        'model',
                        'tag',
                        'Insert Dutta at index 1 and move the other items along.'],
                       ['Edit copy',
                        '[1, 2, 3, 4]',
                        'pass',
                        'check',
                        'Remove Dutta only from the copy. Compare both lists.']],
             'file': '13_list.py',
             'code': 'items = [1, 2, 3]\n'
                     'print(len(items), items[0], items[-1])\n'
                     'items.append(4)\n'
                     'items.insert(1, "Dutta")\n'
                     'backup = items.copy()\n'
                     'backup.remove("Dutta")\n'
                     'print("Original:", items)\n'
                     'print("Copy:", backup)\n'
                     'items.extend([7, 8, 10, 9])\n'
                     'print("Last item:", items.pop())\n'
                     'print("Slice:", items[1:4])\n',
             'source': 'Lab096_List.py and Lab097.py'},
            {'name': 'Nested list',
             'title': 'Row first, then column',
             'note': 'matrix[1][2] selects 6',
             'steps': [['Matrix',
                        '[ 1, 2, 3 ]|[ 4, 5, 6 ]|[ 7, 8, 9 ]',
                        'sky',
                        '',
                        'The matrix contains three lists.'],
                       ['Row 1', '[ 4, 5, 6 ]', 'job', 'search', 'Index 1 gives the second row.'],
                       ['Column 2', '6', 'pass', 'check', 'Index 2 gives the third number in that row.']],
             'file': '13_nested.py',
             'code': 'matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]\n'
                     'print(matrix[1])\n'
                     'print(matrix[1][2])\n'
                     '\n'
                     'numbers = [10, 20, 30, 20, 40]\n'
                     'print("First index:", numbers.index(20))\n'
                     'print("Occurrences:", numbers.count(20))\n'
                     'print(min(numbers), max(numbers), sum(numbers))\n'
                     '\n'
                     'for value in matrix[1]:\n'
                     '    print(value)\n',
             'source': 'Lab098_POP.py'}],
  'try': "Start with ['login', 'cart']. Add ['pay', 'search'] once with append and again on a fresh list "
         'with extend. Compare the lengths.'},
 {'id': 'tuples',
  'menu': 'Tuples',
  'title': 'Tuples and fixed values',
  'accent': 'Tuples',
  'tag': 'Collections',
  'lead': 'A tuple keeps its items in order and its slots stay fixed. Store two site addresses together, '
          'then make a separate list if you need to edit them.',
  'board': 'Make an editable copy',
  'hint': 'The first URL changes in the new list. What does the tuple contain?',
  'section': 'When the order matters',
  'points': [['tag',
              'Create',
              'Separate the values with commas. One item still needs a comma.',
              'single = (3,)'],
             ['search',
              'Read',
              'Index and search a tuple in the same way you would a list.',
              '"Paris" in cities'],
             ['pencil',
              'Convert',
              'Use list to make editable slots and tuple to fix them again.',
              'list(urls)']],
  'story': 'Both structures allow repeated values. In a test suite, you might keep the allowed browser '
           'names in a tuple and collect the failed test names in a list as the run progresses.',
  'focus': 'Why Lab099 stops',
  'explain': 'The original assignment to my_tuple[0] raises TypeError. Create a list first and the '
             'original tuple stays intact.',
  'key': 'fixed = (1, 2, 3)\n'
         'editable = list(fixed)\n'
         'editable[0] = 12\n'
         'print(fixed)     # (1, 2, 3)\n'
         'print(editable)  # [12, 2, 3]',
  'line': 'A tuple fixes which objects its slots refer to. A list inside a tuple can still change.',
  'q': 'What is the difference between (3) and (3,)?',
  'a': '(3) is the integer 3 in parentheses. The trailing comma in (3,) makes a tuple with one item.',
  'demos': [{'name': 'Tuple',
             'title': 'Make an editable copy',
             'note': 'The original tuple keeps its values',
             'steps': [['Fixed tuple',
                        '( “tta.com”,|“sdet.live” )',
                        'sky',
                        '',
                        'Read the first address with urls[0].'],
                       ['Convert',
                        'list(urls)',
                        'job',
                        'tool',
                        'Direct assignment to a tuple slot fails. Build a separate list.'],
                       ['Edit the list',
                        '[ “new.test”,|“sdet.live” ]',
                        'pass',
                        '',
                        'Only the new list changes.']],
             'file': '14_tuple.py',
             'code': 'urls = ("tta.com", "sdet.live")\n'
                     'print(urls[0])\n'
                     'print("sdet.live" in urls)\n'
                     'print(len(urls))\n'
                     '\n'
                     'try:\n'
                     '    urls[0] = "new.test"\n'
                     'except TypeError:\n'
                     '    print("Tuple slots cannot be reassigned")\n'
                     '\n'
                     'editable = list(urls)\n'
                     'editable[0] = "new.test"\n'
                     'print(editable)\n'
                     'print(urls)\n'
                     'print(type(("only",)).__name__)\n',
             'source': 'Lab099_Tuple.py and Lab100_Tuple.py'},
            {'name': 'List update',
             'title': 'Change one item',
             'note': 'Index 2 means the third slot',
             'steps': [['Before',
                        '0   bread|1   butter|2   paneer',
                        'sky',
                        '',
                        'Count from zero. Paneer is at index 2.'],
                       ['Replace', 'items[2]=“milk”', 'job', 'pencil', 'Set the third slot to milk.'],
                       ['After',
                        '0   bread|1   butter|2   milk',
                        'pass',
                        '',
                        'The other positions stay unchanged.']],
             'file': '14_list.py',
             'code': 'items = ["bread", "butter", "paneer"]\n'
                     'print(items[0], items[-1])\n'
                     'items[2] = "milk"\n'
                     'print(items)\n'
                     '\n'
                     'fixed = tuple(items)\n'
                     'print(fixed)\n'
                     'print(type((3,)).__name__)\n'
                     'cities = ("London", "Paris", "Los Angeles", "Tokyo")\n'
                     'print("Paris" in cities, "New Delhi" in cities)\n',
             'source': 'Lab100_Tuple.py and Lab101.py'}],
  'try': 'Add another city to a list made from cities. Turn it back into a tuple. Print both lengths to '
         'show that the original is unchanged.'},
 {'id': 'sets',
  'menu': 'Sets & frozensets',
  'title': 'Sets & frozensets',
  'accent': 'Sets',
  'tag': 'Collections',
  'lead': 'A set keeps distinct values. If login fails twice and cart fails once, you have three '
          'failures but only two different failing tests.',
  'board': 'Count unique tests',
  'hint': 'Watch what happens when the same name appears twice.',
  'section': 'Work with unique values',
  'points': [['search',
              'Membership',
              'Ask whether a test belongs to the set. A set has no numbered positions.',
              '"cart" in failed'],
             ['join',
              'Combine',
              'Union keeps either group. Intersection keeps only shared values.',
              'a | b   ·   a & b'],
             ['tag',
              'Freeze',
              'A frozenset keeps the same members after creation.',
              'frozenset([1, 2, 2])']],
  'story': 'Suppose A holds yesterday’s failing test IDs and B holds today’s. The intersection '
           'identifies repeat failures. B minus A gives the IDs that began failing today.',
  'build': [['Compare two runs',
             'Look at 3 first. It appears in both groups. Now read each difference from left to right.',
             'a = {1, 2, 3}\n'
             'b = {3, 4, 5}\n'
             'print(sorted(a | b))  # [1, 2, 3, 4, 5]\n'
             'print(sorted(a & b))  # [3]\n'
             'print(sorted(a - b))  # [1, 2]\n'
             'print(sorted(b - a))  # [4, 5]'],
            ['Create, update and freeze',
             'Use set() for an empty set. Empty braces create a dictionary. add inserts a member and '
             'remove deletes an existing one. discard also works when an item is missing.',
             'failed = set()\n'
             'failed.add("login")\n'
             'failed.discard("cart")\n'
             'fixed = frozenset(failed)\n'
             'squares = {n ** 2 for n in range(5)}']],
  'line': 'Set display order can vary. sorted gives a predictable list for the classroom. Equal values '
          'such as 1 and True occupy one set entry. Different punctuation in test names makes different '
          'strings.',
  'q': 'Which expression finds new failures today if yesterday is A and today is B?',
  'a': 'B - A. Start from today’s failures and remove every ID already present yesterday. For the sample '
       'that leaves 4 and 5.',
  'try': 'Change the second run to {2, 3, 5}. Predict the intersection and both differences before '
         'rerunning.',
  'demos': [{'name': 'Unique tests',
             'title': 'Remove duplicate test names',
             'note': 'Three failures, two distinct tests',
             'steps': [['List', 'login|cart|login', 'sky', '', 'The list contains three entries.'],
                       ['Convert',
                        'set(failures)',
                        'job',
                        'join',
                        'Add each name. The second login adds no new member.'],
                       ['Unique names',
                        '{ cart, login }',
                        'pass',
                        'check',
                        'Two names remain. Set order can vary.']],
             'file': '15_unique.py',
             'code': 'failures = ["login", "cart", "login"]\n'
                     'unique = set(failures)\n'
                     'print("Failures:", len(failures))\n'
                     'print("Unique tests:", sorted(unique))\n'
                     '\n'
                     'unique.add("pay")\n'
                     'unique.remove("cart")\n'
                     'print(sorted(unique))\n'
                     'print("login" in unique)\n'
                     'print(len({1, True}))\n'
                     'print(sorted({1, 2, 3, 3}))\n',
             'source': '102.py and 104_Set_Advance.py'},
            {'name': 'Set operations',
             'title': 'Compare test IDs',
             'note': 'The overlap contains just 3',
             'steps': [['Yesterday',
                        'A = {1, 2, 3}',
                        'sky',
                        '',
                        'Yesterday’s failures have IDs 1, 2 and 3.'],
                       ['Today', 'B = {3, 4, 5}', 'job', '', 'Today’s failures have IDs 3, 4 and 5.'],
                       ['Shared', 'A & B = {3}', 'pass', '', 'Only test 3 failed both days.']],
             'file': '15_operations.py',
             'code': 'a = {1, 2, 3}\n'
                     'b = {3, 4, 5}\n'
                     '\n'
                     '# sorted() makes the output easy to compare.\n'
                     'print("Either:", sorted(a | b))\n'
                     'print("Both:", sorted(a & b))\n'
                     'print("Only A:", sorted(a - b))\n'
                     'print("Only B:", sorted(b - a))\n',
             'source': '103_SET.py'},
            {'name': 'Frozen set',
             'title': 'Build a fixed set',
             'note': 'A union creates a new frozenset',
             'steps': [['Input', '[1, 2, 3, 3]', 'sky', 'file', 'The list repeats the number 3.'],
                       ['Freeze',
                        'frozenset|{1, 2, 3}',
                        'job',
                        '',
                        'The frozen collection keeps three distinct members.'],
                       ['Union with {4}',
                        '{1, 2, 3, 4}',
                        'pass',
                        'join',
                        'The new collection includes 4. The old one is unchanged.']],
             'file': '15_frozen.py',
             'code': 'squares = {n ** 2 for n in range(5)}\n'
                     'print(sorted(squares))\n'
                     '\n'
                     'fixed = frozenset([1, 2, 3, 3])\n'
                     'print(sorted(fixed))\n'
                     'print(2 in fixed)\n'
                     'larger = fixed | {4}\n'
                     'print(sorted(larger))\n'
                     'print(sorted(fixed))\n',
             'source': '105_Extra.py'}]},
 {'id': 'map-filter',
  'menu': 'Map & filter',
  'title': 'Map & filter',
  'accent': 'filter',
  'tag': 'Processing data',
  'lead': 'Use map to transform every value. Use filter to keep only values that pass a condition. Both '
          'work well with short functions.',
  'board': 'Process test data',
  'hint': 'Compare how many values enter and leave each step.',
  'section': 'Change a value or select it?',
  'points': [['tool',
              'Map',
              'Apply a function to each item, such as converting milliseconds into seconds.',
              'map(lambda x: x / 1000, times)'],
             ['search',
              'Filter',
              'Test each item. Keep the original value whenever the test is truthy.',
              'filter(lambda s: s > 1.5, seconds)'],
             ['file',
              'Collect',
              'Both operations produce iterators. list reads the values into a collection you can '
              'display.',
              'list(results)']],
  'story': 'A dashboard receives 1200, 1500 and 1800 milliseconds. Map produces 1.2, 1.5 and 1.8 '
           'seconds. Filtering for values above 1.5 seconds keeps only 1.8. Exactly 1.5 is on the '
           'boundary.',
  'focus': 'Trace one row at a time',
  'explain': 'First map converts a measurement. Then filter tests that converted number. The work '
             'happens as list requests the next value.',
  'key': 'times = [1200, 1500, 1800]\n'
         'seconds = map(lambda ms: ms / 1000, times)\n'
         'slow = filter(lambda s: s > 1.5, seconds)\n'
         'print(list(slow))  # [1.8]',
  'line': 'An iterator is consumed as you read it. Calling list twice on the same exhausted map produces '
          'an empty list the second time. Save the first list if you plan to reuse the values.',
  'q': 'What changes if the filter uses >= 1.5 instead of > 1.5?',
  'a': 'The result becomes [1.5, 1.8] because the boundary value is now included.',
  'try': 'Choose Filter. Change PASS to FAIL in the condition. Predict the two values that remain. Try '
         'map with the same condition to see a Boolean for each input.',
  'demos': [{'name': 'Map',
             'title': 'Convert milliseconds to seconds',
             'note': 'One input gives one output',
             'steps': [['Milliseconds', '1200|1500|1800', 'sky', '', 'Start with three response times.'],
                       ['Map', 'ms / 1000', 'job', 'tool', 'Divide each time by one thousand.'],
                       ['Seconds',
                        '1.2|1.5|1.8',
                        'pass',
                        '',
                        'There are still three values, now expressed in seconds.']],
             'file': '16_map.py',
             'code': 'times_ms = [1200, 1500, 1800]\n'
                     'seconds = map(lambda ms: ms / 1000, times_ms)\n'
                     'print(list(seconds))\n'
                     'print(list(seconds))  # already consumed\n'
                     '\n'
                     'print(list(map(str.upper, ["pramod", "dutta", "qa", "lucky"])))\n'
                     'print(list(map(lambda n: n ** 2, [1, 2, 3, 4, 5])))\n',
             'source': '109_Map.py, 110_Map2.py and 111_Map_IQ.py'},
            {'name': 'Filter',
             'title': 'Keep passing checks',
             'note': 'Repeated matches stay in the answer',
             'steps': [['Results', 'PASS, FAIL|PASS, SKIP|FAIL', 'sky', '', 'Read all five results.'],
                       ['Filter',
                        'status == “PASS”',
                        'job',
                        'search',
                        'Only the first and third positions match.'],
                       ['Kept values',
                        'PASS, PASS',
                        'pass',
                        'check',
                        'Two original strings survive the filter.']],
             'file': '16_filter.py',
             'code': 'results = ["PASS", "FAIL", "PASS", "SKIP", "FAIL"]\n'
                     'passed = list(filter(lambda status: status == "PASS", results))\n'
                     'print(passed)\n'
                     '\n'
                     'numbers = [1, 2, 3, 4, 5, 6]\n'
                     'print(list(filter(lambda n: n % 2 == 0, numbers)))\n'
                     '\n'
                     'names = ["QA", "", "Automation", "", "Tester"]\n'
                     'print(list(filter(lambda name: name != "", names)))\n',
             'source': '106.py, 107_Lab.py and 108.py'},
            {'name': 'Map + filter',
             'title': 'Find slow requests',
             'note': 'Choose seconds above 1.5',
             'steps': [['Milliseconds', '1200, 1500, 1800', 'sky', '', 'Read three measurements.'],
                       ['Map', '1.2, 1.5, 1.8', 'job', 'tool', 'Convert all three values to seconds.'],
                       ['Filter', '[1.8]', 'pass', 'search', 'Only 1.8 exceeds the threshold.']],
             'file': '16_both.py',
             'code': 'times_ms = [1200, 1500, 1800]\n'
                     'seconds = map(lambda ms: ms / 1000, times_ms)\n'
                     'slow = filter(lambda s: s > 1.5, seconds)\n'
                     'print(list(slow))\n',
             'source': '111_Map_IQ.py and 106.py'}]},
 {'id': 'dict',
  'menu': 'Dictionaries',
  'title': 'Python dictionaries',
  'accent': 'dictionaries',
  'tag': 'Processing data',
  'lead': 'A dictionary connects a key to a value. Ask for the key role and Python finds the tester’s '
          'job. You can also look up information inside nested records.',
  'board': 'Find a value by its key',
  'hint': 'Look up a field, change it, then read it again.',
  'section': 'Three ways to use a dictionary',
  'points': [['tag',
              'Look up',
              'Use square brackets for a required key. Use get for an optional one.',
              'tester.get("age", "Unknown")'],
             ['tool',
              'Update',
              'Assign a value to a key to add or replace that entry.',
              'tester["role"] = "SDET"'],
             ['split',
              'Loop',
              'items() lets you read each key together with its value.',
              'for k, v in tester.items():']],
  'story': 'A JSON response might contain a list of students. Follow the structure one step at a time. '
           'An integer chooses a position in a list. A string key chooses a field inside a dictionary.',
  'build': [['Find Murthy’s office',
             'Select the third student with index 2. Then open address and look up office_address. '
             'Select Nested lookup above to see the complete data.',
             'student = students[2]\n'
             'address = student["address"]\n'
             'print(address["office_address"])  # vizag'],
            ['Combine two sequences',
             'zip pairs corresponding items and stops at the shorter input. In 116_Dict_Imp.py, two keys '
             'have no partners. Use strict=True to catch unequal lengths.',
             'keys = ["name", "role", "experience", "abc"]\n'
             'values = ["Aman", "SDET"]\n'
             'tester = dict(zip(keys, values))\n'
             'print(tester)\n'
             '# Only name and role get values.'],
            ['Check the keys',
             'Membership checks keys. A missing required key raises KeyError. Two dictionaries with the '
             'same key-value pairs compare equal even when inserted in different orders.',
             'd = {"name": "Aman", "role": "SDET"}\n'
             'del d["role"]\n'
             'print("role" in d)  # False\n'
             'print(d.get("role", "Unknown"))  # Unknown']],
  'line': 'Keys are unique. Assigning a second value to the same key replaces its old value. If a test '
          'has several attempts, store a list of results under its name so you can keep the whole '
          'history.',
  'q': 'Does changing the order of key-value pairs change dictionary equality?',
  'a': "No. {'a': 1, 'b': 2} and {'b': 2, 'a': 1} compare equal. Iteration still follows each "
       'dictionary’s insertion order.',
  'try': 'Choose Nested lookup. Change the student index from 2 to 0 and print the name and office. Then '
         'replace office_address with a missing key and try get.',
  'demos': [{'name': 'Read & update',
             'title': 'Find a value by its key',
             'note': 'The key stays the same when the value changes',
             'steps': [['Record',
                        'name → Aman|role → SDET|age → 34',
                        'sky',
                        '',
                        'Each field connects a key to its value.'],
                       ['Look up',
                        'tester[“role”]',
                        'job',
                        'search',
                        'Read the value SDET with the role key.'],
                       ['Replace',
                        'Manual Tester',
                        'pass',
                        'pencil',
                        'Assign a new role. There is still only one role key.']],
             'file': '17_dict.py',
             'code': 'tester = {"name": "Aman", "age": 34, "role": "SDET"}\n'
                     'print(tester["role"])\n'
                     'tester["role"] = "Manual Tester"\n'
                     'del tester["age"]\n'
                     'print("age" in tester)\n'
                     'print(tester.get("age", "Unknown"))\n'
                     '\n'
                     'for key, value in tester.items():\n'
                     '    print(key, value)\n',
             'source': '112_Dict.py'},
            {'name': 'Nested lookup',
             'title': 'Find Murthy’s office',
             'note': 'List index first, then dictionary keys',
             'steps': [['Index 2', 'students[2]', 'sky', 'file', 'Select the third student.'],
                       ['Student',
                        'Murthy',
                        'job',
                        'search',
                        'Look at the address field of Murthy’s dictionary.'],
                       ['Address', 'office_address', 'model', 'tag', 'Read the office_address key.'],
                       ['Value', 'vizag', 'pass', 'check', 'The final value is the string vizag.']],
             'file': '17_nested.py',
             'code': 'students = [\n'
                     '    {"name": "Pramod", "address": {"office_address": "KA"}},\n'
                     '    {"name": "Amit", "address": {"office_address": "KA"}},\n'
                     '    {"name": "Murthy", "address": {"office_address": "vizag"}},\n'
                     ']\n'
                     '\n'
                     'student = students[2]\n'
                     'address = student["address"]\n'
                     'print(student["name"])\n'
                     'print(address["office_address"])\n'
                     'print(students[2]["address"]["office_address"])\n',
             'source': '114_Dict_IQ.py and 115_DictIQ2.py'},
            {'name': 'Zip',
             'title': 'Pair keys with values',
             'note': 'Four keys and two values give just two pairs',
             'steps': [['Keys', 'name, role,|experience, abc', 'sky', '', 'There are four keys.'],
                       ['Values',
                        'Aman, SDET',
                        'job',
                        '',
                        'Two values are available. zip stops when the shorter list ends.'],
                       ['Dictionary',
                        '2 pairs',
                        'pass',
                        'file',
                        'The keys experience and abc have no partners. Use strict=True to catch this.']],
             'file': '17_zip.py',
             'code': 'keys = ["name", "role", "experience", "abc"]\n'
                     'values = ["Aman", "SDET"]\n'
                     'tester = dict(zip(keys, values))\n'
                     'print(tester)\n'
                     'print({"a": 1, "b": 2} | {"c": 3, "d": 4})\n'
                     'print({"a": 1, "b": 2} == {"b": 2, "a": 1})\n'
                     '\n'
                     '# Catch mismatched lengths when every value matters.\n'
                     'try:\n'
                     '    dict(zip(keys, values, strict=True))\n'
                     'except ValueError:\n'
                     '    print("Different lengths")\n',
             'source': '116_Dict_Imp.py and 118_IQ.py'},
            {'name': 'Count letters',
             'title': 'Count a repeated letter',
             'note': 'Each appearance adds one to the stored count',
             'steps': [['Read', 'automation', 'sky', 'file', 'Read the string from left to right.'],
                       ['First a',
                        '0 + 1 = 1',
                        'job',
                        'tag',
                        'The first a has no key yet. get returns the default 0.'],
                       ['Second a',
                        '1 + 1 = 2',
                        'model',
                        'pencil',
                        'The second a finds 1 already stored.'],
                       ['Look up',
                        'counts["a"] → 2',
                        'pass',
                        'check',
                        'Look up the count after the loop finishes.']],
             'file': '17_counts.py',
             'code': 'counts = {}\n'
                     'for char in "automation":\n'
                     '    counts[char] = counts.get(char, 0) + 1\n'
                     'print(counts)\n'
                     'print(counts["a"])\n'
                     '\n'
                     'vowels = [c for c in "hello, world!" if c in "aeiou"]\n'
                     'print(len(vowels), vowels)\n',
             'source': '117_IQ.py and 119_Count_Vowel.py'}]}]
