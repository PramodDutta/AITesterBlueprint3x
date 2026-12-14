"""Classroom labs for the first six AI Tester Blueprint 3x chapters.

Each step contains a title, walkthrough, copyable specimen and observable check.
All teaching examples run or can be inspected without service credentials.
"""

tutorials = {
    1: dict(
        outcome=(
            "Make a two-row experiment log that shows how one extra word changes an attention calculation. "
            "Use it to explain which parts of a generated checkout test still need a product requirement."
        ),
        setup=(
            "Open chapter_01_LLM_Basics/attention_interactive.html in a browser. "
            "Keep attention_is_all_you_need.html nearby for the illustrated explanation of query, key and value. "
            "Both files contain their own example calculations. If you only have this booklet, follow the measured rows below with a calculator. "
            "No model account or Python installation is needed."
        ),
        why=(
            "A language model predicts a next token using context. Self-attention helps it build that context. "
            "A query describes what one position is looking for. A key supplies something to compare with the query. "
            "A value carries information that can contribute to the result. One attention head calculates a set of mixing weights, then combines the values. "
            "Several heads can produce different mixtures. This demo uses seeded numbers and lets every position see every other position. "
            "A trained model learns its projections. A causal language model also masks future positions. "
            "The demo lets us check the arithmetic without claiming to read the reasoning of a live model."
        ),
        steps=[
            (
                "Freeze the settings",
                "Type the short request below and choose Compute Attention. Record the model width, head count and random seed before changing anything. "
                "The page lowercases the sentence and separates words at whitespace. Each word gets a six-number embedding, a numerical representation of that word. "
                "Real tokenizers can split a single word into smaller pieces. Here we can easily count the pieces ourselves.",
                """Run A     test the cart
d_model   6
heads     2
seed      42
positions 0 = test    1 = the    2 = cart""",
                "Tokenize shows three tokens. The embedding table has three rows and six columns. Each head uses three numbers per query."
            ),
            (
                "Read across one row",
                "In the first head, follow the query for test across the three keys. "
                "The page multiplies corresponding numbers and adds them to get a score for each pair. "
                "It divides each score by the square root of three, then applies softmax to turn the scores into positive shares. "
                "Hover over a heatmap cell for more digits than the table displays.",
                """Query        test
Columns      test      the      cart
Raw score    2.4582    1.1665   -0.1479
Weight       0.5895    0.2796    0.1309
Sum          0.5895 + 0.2796 + 0.1309 = 1.0000""",
                "The rightmost cell in the test row is about 0.1309. Its raw score is negative but its share is positive."
            ),
            (
                "Calculate one output number",
                "Choose test (row 0) in the output calculation. Find the first column in the Value table. "
                "Multiply each number by the weight in the corresponding position of the test row. Add the three products. "
                "Repeat with the next column if you want to check the second coordinate. The page uses full precision, so allow a small rounding difference.",
                """First coordinate of each value
test     0.5391
the     -0.6064
cart    -0.5217

0.5895 × 0.5391 + 0.2796 × (-0.6064) + 0.1309 × (-0.5217)
≈ 0.080""",
                "The first output row rounds to 0.08, 0.17 and 0.99. The three output numbers need not sum to one."
            ),
            (
                "Change only the input",
                "Insert empty before cart, keeping the original seed and head count. Recompute and locate cart by name because it has moved one column. "
                "The new key shares the attention budget. The earlier words retain their raw pair scores in this example. "
                "Write a separate QA note naming the missing product rule before you ask for an expected result.",
                """Run B     test the empty cart
Columns   test      the       empty     cart
Weight    0.4922    0.2335    0.1651    0.1093

Known     The cart contains no items.
Question  What should checkout do with an empty cart?""",
                "The grid grows to four by four. The share for cart falls from about 0.1309 to 0.1093. Neither row establishes a product rule."
            ),
        ],
        trouble=[
            ("My numbers differ.", "Restore seed 42, width 6 and two heads. Remove punctuation after cart. This tokenizer keeps punctuation attached to the word."),
            ("A column adds up to more than one.", "Each query distributes its weight across a row. Add one horizontal row. Rounded cells may differ slightly from one."),
            ("My model still invents a banner.", "The new adjective describes the input state. Supply a verified checkout rule or ask the model to record the missing behavior as an open question."),
        ],
        challenge=(
            "Select the preset “the bank by the river”. Predict what happens to the two columns headed the in the first row. "
            "Would equal values prove that a model understands the riverbank meaning?"
        ),
        solution=(
            "The two columns both receive about 0.2060. The page derives an embedding from the word alone and adds no position signal. "
            "Identical words therefore give identical keys within a head. The equality tells us how this toy calculation works. "
            "To check meaning, supply a passage with a known interpretation and evaluate the answer against it."
        ),
        teacher=(
            "Hide the output table and ask whether all positive weights guarantee a positive result. "
            "A student can point to the negative values in the first column. A weighted sum can be negative even when all the weights are positive."
        ),
    ),
    2: dict(
        outcome=(
            "Write a reusable RICE-POT prompt, a small booking test with a source reference, and a review note that catches a requirement copied from the wrong product."
        ),
        setup=(
            "In chapter_02_Prompt_Eng, open Anti_Hallucinations_Rules.md and Project1_TC_Gen/RICE-POT-TestCase-Prompt.md. "
            "In the same project, find CreateBooking in Restful-booker.pdf. Keep the output CSV and Restful_Booker_API_Test_Cases.md in separate tabs. "
            "The sample below is enough for paper practice. A chat tool is optional. There is no need to contact a booking service or submit a login."
        ),
        why=(
            "A generated test case is a proposal. Its expected result becomes useful when another tester can locate the evidence and decide what would fail. "
            "RICE-POT separates who is writing, which task to perform, what input to trust and how to present a result. "
            "The example row shows formatting. If you leave business details in that row, a model may reuse those details in the next product. "
            "The repository contains a VWO login exercise and a booking API exercise side by side. That makes it a good place to practice tracking where a claim came from."
        ),
        steps=[
            (
                "Collect facts and gaps",
                "Find Booking – CreateBooking in the PDF and copy only the JSON example into your notes. "
                "Separate the request fields from the response fields. Underline the example value of bookingid and circle its documented type. "
                "An identifier assigned by a service can change. The type is a better check than demanding that every new booking receive the example number.",
                """B1   CreateBooking examples in Restful-booker.pdf
POST /booking
firstname Jim        lastname Brown
totalprice 111       depositpaid true
checkin 2018-01-01   checkout 2019-01-01
additionalneeds Breakfast
Example response   HTTP 200, bookingid 1, booking object
Documented type    bookingid is a number
Missing here       response-time target""",
                "Your notes identify a numeric response field, one example value and one open question. Keep the dates inside bookingdates in a JSON payload."
            ),
            (
                "Write the seven instructions",
                "Use the worked template for structure and replace its VWO details with the booking excerpt. Give the evidence a short local label, B1, and append the notes above. "
                "Keep the sample row free of product-specific behavior. Give the model a way to stop when a requested detail is absent. "
                "You can also act as the model and fill in the answer by hand.",
                """Role           API tester
Instructions   Draft one positive booking test.
Context        Use only the B1 notes supplied below.
Example        ID | Action | Check | Evidence
Parameters     Leave unsupported requirements out of the row.
               For unknowns write “Insufficient information to determine.”
Output         One test row, then a separate note on timing.
Tone           Brief and factual.""",
                "All seven parts are present. The requested row has exactly four columns and a separate place for the unanswered timing question."
            ),
            (
                "Review the generated case",
                "Read the row as if another student will automate it tomorrow. Find the action, input and observable result. "
                "Trace each comparison to B1. Here the sample booking object echoes the price, so retain that check for this example. "
                "Reject an invented performance threshold. If the destination expects CSV, keep the timing note outside the file and quote fields containing commas.",
                """ID | Action | Check | Evidence
B01 | POST /booking with B1 | Numeric bookingid and price 111 | B1

Timing   Insufficient information to determine.

Reject   bookingid must equal 1 on every request
Reject   response arrives in less than 200 ms""",
                "A reviewer can find bookingid at the response root and totalprice inside booking. A slow response alone cannot fail the case without an agreed limit."
            ),
            (
                "Detect a product mix-up",
                "Open the first row in the output CSV. Follow its navigation step and identify the product being tested. "
                "Compare that row with your booking case. Next open the Selenium project inside Project2_Selenium_Framework/AdvanceSeleniumFramework. "
                "Read the page object and the corresponding test method. This shows how to separate a reusable browser check from the assertion that decides whether the test passes.",
                """Booking notes       POST /booking
CSV TC-LOGIN-001    app.vwo.com
Java page object    LoginPage.java
Page check          isLoginPageLoaded()
Java test           ValidLoginTest.java
Test method         verifyLoginPageIsLoaded()
Assertion           Assert.assertTrue(loginPage.isLoginPageLoaded(), ...)""",
                "Label the CSV as a login example. Keep it out of the booking test set. The Java test calls the page object and asserts the returned Boolean."
            ),
        ],
        trouble=[
            ("Every response must have ID 1.", "The prompt treated example data as a constant. Add the declared numeric type and explicitly allow a newly assigned identifier."),
            ("My booking case contains a login screen.", "Search the prompt for VWO and copied login steps. Replace old context and examples, then regenerate only the affected row."),
            ("The CSV imports a note as a test.", "Split the evidence review and final export into two requests. Export only the header and approved records with matching column counts."),
        ],
        challenge=(
            "A teammate proposes a negative case that omits totalprice and demands HTTP 422 plus the message “Price missing”. "
            "Use B1 alone. Write the part you can retain and the question you must send back to the product team."
        ),
        solution=(
            "Keep a proposed investigation that removes totalprice from the otherwise unchanged sample. Mark the expected response as “Insufficient information to determine.” "
            "Ask whether the field is mandatory and what response the API promises when it is absent. A success example cannot settle either point."
        ),
        teacher=(
            "Cover the evidence column and ask students which test a new hire could defend, “bookingid is numeric” or “bookingid is always 1”. "
            "Reveal the PDF field definition and have them name the distinction between a contract and an example."
        ),
    ),
    3: dict(
        outcome=(
            "Turn a fictional Jira ticket into a test plan excerpt. Run the project’s own reader and renderer on sample data, then verify all thirteen sections and one unknown owner."
        ),
        setup=(
            "Open chapter_03_BLAST_FW_JIRA_AI_AGENT and locate server.js, architecture/test-plan-template.md and the tools folder. "
            "Run each example independently here with Node.js 18+ and Bash or zsh. "
            "Alternatively, trace the checks on paper. The live app needs npm dependencies, training Jira access and a Groq key. "
            "These examples run offline."
        ),
        why=(
            "B.L.A.S.T. separates test design from document formatting. "
            "Blueprint fixes the goal and data shape. Link checks the integrations. Architect separates the written procedures, the coordinating code and individual tools. "
            "Stylize gives the plan a consistent layout. Trigger defines how somebody starts a run. "
            "The app’s POST /api/generate handler coordinates fetchIssue, generateTestPlan and renderMarkdown. "
            "A clean layout can hide an invented deadline. A valid ticket may lack a description."
        ),
        steps=[
            (
                "Define the test decision",
                "Start with one invented ticket. Copy its acceptance rule exactly and write a concrete comparison for a single currency. "
                "Record the test inputs separately from the product rule so that nobody mistakes a sample amount for a permanent price. "
                "Use the service total as the reference because the ticket explicitly says which values must agree. Keep scheduling details open.",
                """Key          CART-7
Summary      Display the discounted cart total
Rule         The displayed total must equal the API total.
Test data    API total 80.00 USD, displayed total 80.00 USD
Control      API total 80.00 USD, displayed total 85.00 USD
Owner        TBD
Dates        TBD""",
                "The first pair passes. The control fails by 5.00 USD. Neither comparison establishes how the API should calculate a discount."
            ),
            (
                "Read a nested description",
                "Jira can represent a description as nested blocks in Atlassian Document Format. A text node holds the words inside a paragraph. "
                "Try the small object below with normalizeIssue from tools/jiraClient.js. The function walks the contents, extracts text and supplies defaults for absent fields. "
                "This isolates the reader from the network. Inspect the normalized description before asking a model to use it.",
                """node --input-type=module <<'JS'
import { normalizeIssue } from './tools/jiraClient.js'
const rule = 'The displayed total must equal the API total.'
const text = { type: 'text', text: rule }
const para = { type: 'paragraph', content: [text] }
const description = { type: 'doc', content: [para] }
const fields = { summary: 'Display discounted total', description }
const issue = normalizeIssue({ key: 'CART-7', fields })
console.log(issue.key, issue.description, issue.assignee)
JS""",
                "Expect CART-7, the exact rule and null for the missing assignee."
            ),
            (
                "Review a proposed plan",
                "Read buildMessages in tools/testPlan.js. It supplies the issue and a target JSON shape. "
                "Write a few fields by hand to simulate a candidate response. Name the evidence needed to start, the observation needed to finish and a risk to the measurement. "
                "The plan proposes these checks. Ask the team to confirm them separately from the ticket’s stated rule.",
                """{
  "sourceIssue": "CART-7",
  "entryCriteria": ["A sample cart and its API total are available."],
  "exitCriteria": ["Every agreed display matches its paired API total."],
  "schedule": [{"phase": "Compare", "owner": "TBD", "dates": "TBD"}],
  "risks": [{
    "risk": "The cart changes between readings.",
    "mitigation": "Capture both readings for the same cart version."
  }]
}""",
                "Both criteria are arrays. The schedule holds one object with two unknown values. The risk has a matching mitigation."
            ),
            (
                "Test the layout separately",
                "Pass a minimal local fixture to the real Markdown renderer. This intentionally sparse plan checks how empty lists and missing table cells display. "
                "The renderer expects arrays for schedule, risks and approvals. Count the second-level headings and inspect the schedule line. "
                "Once you trust the layout, compare any generated plan against the issue before using the separate save action.",
                r"""node --input-type=module <<'JS'
import { renderMarkdown } from './tools/testPlan.js'
const plan = {title: 'Cart', sourceIssue: 'CART-7', testPlanId: 'TP-CART-7',
  objective: 'Compare totals', scope: {}, defectReporting: 'TBD',
  schedule: [{ phase: 'Compare' }], risks: [], approvals: [] }
const issue = { issueType: 'Story', priority: 'TBD', status: 'Draft' }
const md = renderMarkdown(plan, issue)
console.log(md.match(/^## /gm).length)
console.log(md.includes('| Compare | TBD | TBD |'))
JS""",
                "The script prints 13 followed by true. This is a layout check. No Jira ticket was fetched and no plan was sent to a model."
            ),
        ],
        trouble=[
            ("Node cannot find the module.", "Run the command from the folder that contains tools and package.json. Keep the --input-type=module flag when feeding a script through standard input."),
            ("The plan loses a requirement.", "Inspect issue.description after normalization. If the rule lives in a separate custom field, confirm the field mapping with the team before generating cases."),
            ("A valid plan shows the wrong ticket.", "Compare sourceIssue and testPlanId against the original key. The code supplies defaults for missing values, but a nonempty incorrect key still needs review."),
        ],
        challenge=(
            "CART-8 requires free delivery at a subtotal of at least 500 rupees. Use whole-rupee inputs of 499, 500 and 501. Draft an exit criterion and identify one fact the ticket leaves open."
        ),
        solution=(
            "Require a zero delivery fee at 500 and 501 for the agreed examples. At 499, ask which fee policy applies before setting an exact expectation. "
            "The inclusive threshold justifies the two zeroes. It supplies no amount below the boundary."
        ),
        teacher=(
            "Change the owner in the fixture to an invented name. Ask whether the heading count detects the problem. "
            "It stays at thirteen. The schedule comparison catches the change, and a reviewer must still verify any actual assignment."
        ),
    ),
    4: dict(
        outcome=(
            "Trace a batch of two Jira keys through the n8n workflow and produce a preview of spreadsheet rows. Prove that replaying an unchanged test case updates its row instead of creating a duplicate."
        ),
        setup=(
            "Open chapter_04_AI_Agents_n8n/n8n_AIAgent/AI_3X_04_Read_PRD_TestCases_Excel_v2.json in a text editor. "
            "Use a blank local spreadsheet or paper for output. If you have n8n, inspect an inactive copy on the canvas. "
            "Keep triggers inactive and disconnect external tools for this walkthrough. Live execution requires separate Jira, model and Google Sheets connections. "
            "The fictional values here replace those calls."
        ),
        why=(
            "A trigger starts a workflow. An ordinary connection passes items between nodes. A tool connection makes an action available for an agent to call. "
            "These distinctions explain why drawing a Google Sheets node near an agent cannot guarantee any rows will be written. "
            "In QA Buddy the chat message starts a conversation. The Jira agent adds a tool that can create tickets. The PRD workflow reads a ticket and drafts cases. "
            "The v2 export adds a separate CSV loop. We can check the shape of data at every handoff before connecting services that change shared records."
        ),
        steps=[
            (
                "Inspect the CSV boundary",
                "Copy the three lines below into a scratch CSV. Search the export for Upload CSV with JIRA IDs, then Extract JIRA IDs from CSV. "
                "The form puts the uploaded file in csvFile. The extraction node uses the first row as column names. "
                "Look for the expression in Fetch Ticket Details and compare its spelling with your header, including the capital I.",
                """jiraId
CART-7
CART-8""",
                "There are two input items. The first item has jiraId equal to CART-7. The expression $json.jiraId can read both keys in turn."
            ),
            (
                "Follow one loop turn",
                "Draw two exits from Loop Over JIRA IDs. The processing branch fetches ticket details and sends them to Generate Test Cases with AI. "
                "Its output returns to the loop. The completion branch reaches All Tickets Processed. "
                "Use the specimen below in place of the first fetch and underline the three values that the prompt takes from it.",
                """{
  "key": "CART-7",
  "fields": {
    "summary": "Apply and remove a coupon",
    "description": "A coupon changes 100 to 80. Removal restores 100."
  }
}""",
                "You should read key, fields.summary and fields.description. The prompt now has a measurable rule for applying the coupon and another for removing it."
            ),
            (
                "Preview individual tool calls",
                "Read the system message on the batch agent. It asks for five to ten grounded cases and one sheet operation per case. "
                "For this small rehearsal, sketch only the two supported examples. Use the real identifier pattern. "
                "The reduced preview below omits columns to fit on paper. In a full row, keep actual result, assignee, execution date and notes empty until someone supplies them.",
                """Test Case ID | Test Steps         | Expected Result | Status
CART-7-TC-01 | Apply the coupon   | Total is 80     | Not Executed
CART-7-TC-02 | Remove the coupon  | Total is 100    | Not Executed

Precondition for TC-01   Cart total is 100.
Precondition for TC-02   The coupon is active.""",
                "Two different IDs identify two separate proposals. Both carry the ticket prefix. A test case drafted by an agent has no observed result yet."
            ),
            (
                "Replay and reconcile",
                "Find the matchingColumns setting on Append or update row in sheet in Google Sheets. It uses Test Case ID. "
                "Add one proposed case from the second ticket. Then replay the first ticket’s first row with clearer wording and the same ID. "
                "Track the number of unique keys separately from the number of attempted operations. Compare each updated step with its earlier meaning.",
                """CART-8   Free delivery starts at 500.
Operation 1   CART-7-TC-01   Apply coupon
Operation 2   CART-7-TC-02   Remove coupon
Operation 3   CART-8-TC-01   Check delivery fee at 500
Operation 4   CART-7-TC-01   Apply coupon to the cart worth 100""",
                "The preview ends with three distinct rows after four operations. CART-7-TC-01 contains the revised wording. The second ticket keeps its own row."
            ),
        ],
        trouble=[
            ("The issue key is blank.", "Check the header for jiraId instead of Jira ID. Inspect the extracted item before testing any connection. The file field csvFile and the column jiraId serve different purposes."),
            ("Two cases appear in one cell.", "Inspect the tool-call preview. Separate each proposed case into its own operation with its own Test Case ID and individual column values."),
            ("The completion message appears but cases are missing.", "All Tickets Processed sets a fixed summary. Compare the distinct ticket prefixes and case IDs against the input list and investigate missing calls."),
        ],
        challenge=(
            "Run a paper replay with CART-7, CART-8 and CART-7 again. Suppose the agent swaps the order of the two CART-7 tests on its second pass. "
            "Would counting three rows catch a problem? Explain how to protect earlier results."
        ),
        solution=(
            "The count stays at three, but the repeated run can put Remove under the old Apply identifier. "
            "Deduplicate incoming keys for this batch and maintain a reviewed mapping from each scenario to a stable ID. "
            "Compare changed rows before updating an existing sheet, especially when someone has already executed a test."
        ),
        teacher=(
            "Ask one student to be the trigger, another the agent and a third the sheet. Give the agent two cards with the same identifier. "
            "The sheet student should revise one row and ask whether the two cards describe the same action."
        ),
    ),
    5: dict(
        outcome=(
            "Build an evidence table from two Playwright JSON reports. Trace how a LangFlow app receives the files, then write a rerun recommendation that distinguishes a recovered retry from a repeated failure."
        ),
        setup=(
            "In chapter_05_AI_Agents_LangFlow, open flaky_test_analyzer_ai_Agent/ui/samples/result-one.json and result-two.json. "
            "The tables below reproduce the key observations from these files. Use them if the repository is unavailable. "
            "For an optional live walkthrough, import Project/AI3X_002_Flaky_Test_AIAgent.json into a training LangFlow instance, configure its model and use the React UI instructions. "
            "Keep private logs and keys out of the sample reports."
        ),
        why=(
            "LangFlow joins components on a canvas. The analyzer’s two File inputs provide the observations, the agent interprets them and the output returns a report. "
            "There are two useful comparisons. Within one build, Playwright records the attempts for a test, including retries. Across builds, the same test can change status because code, data or the environment changed. "
            "A failed attempt followed by a passing retry gives different evidence from a failure that appears after a new deployment. "
            "Use the raw attempt list to test the agent’s conclusions against the four rows of the opening example."
        ),
        steps=[
            (
                "Check the report totals",
                "Find stats near the end of each JSON file. The UI preview in src/lib/playwright.js adds expected, unexpected, flaky and skipped. "
                "Compute those totals before interpreting a drop in passes. Compare the test titles too, because equal totals can hide different tests. "
                "A skipped test occupies a slot in the report but gives no pass or fail observation for that run.",
                """Report            expected  unexpected  flaky  skipped
result-one.json       4          0         0       0
result-two.json       1          1         1       1

Total A = 4 + 0 + 0 + 0
Total B = 1 + 1 + 1 + 1""",
                "Each report lists four tests. Build B has one skipped case, leaving three cases with executed attempts."
            ),
            (
                "Match the attempts",
                "Open the specs in each suite. For each title, read the test’s results array in order and copy each status. "
                "In larger reports, include the project, file and suite path to distinguish similarly named tests. "
                "Keep the retry sequence visible even if the last attempt passed. A final green mark can hide a timeout.",
                """Test                         A          B
user can add item to cart    passed     passed
user can apply coupon        passed     failed → passed
user can complete payment    passed     failed → failed
guest checkout works         passed     skipped

Coupon   Timeout 5000ms exceeded waiting for coupon banner
Payment  Expected Payment successful, received Gateway error 502""",
                "Only the coupon test recovered on retry. Payment failed twice in B but passed in A. No test failed in both builds."
            ),
            (
                "Trace the file handoff",
                "Inspect src/lib/api.js under the UI folder. The client uploads each file and receives a server path. "
                "It then submits the analyzer request with a tweaks object keyed by the two File component IDs. "
                "Write the routing below on paper, replacing the placeholders with distinct sample paths. A filename on the student’s laptop cannot by itself tell the remote component where to read.",
                """POST /api/v1/files/upload/{flowId}     A returns pathA
POST /api/v1/files/upload/{flowId}     B returns pathB
POST /api/v1/run/{flowId}?stream=false

tweaks
    [fileIdA]  →  { path: [pathA] }
    [fileIdB]  →  { path: [pathB] }

Input question   Which failures deserve a rerun?""",
                "Two uploads feed one run. Each File component has its own server-returned path. Confirm the component IDs against the imported flow."
            ),
            (
                "Write a defensible recommendation",
                "Use the three sections described in PROMPTS.md. Label the scope of any repeated failure explicitly. Attach the coupon timeout to a rerun under the same revision and browser settings. "
                "Keep both payment errors for the team investigating that change. Record the skipped guest case as a coverage gap. "
                "The error message alone cannot identify the root cause of the payment failure.",
                """FLAKY_TESTS
Coupon in B failed once and passed on retry.

CONSISTENT_FAILURES
Across A and B, none. Within B, payment failed twice.

RERUN_RECOMMENDATION
Repeat coupon under the same conditions and collect a trace.
Investigate both payment attempts. Check why guest was skipped.""",
                "Every claim traces to a report row. A recovered retry, a repeated failure and a skipped test receive different next actions."
            ),
        ],
        trouble=[
            ("The agent says both builds are identical.", "Check that the two uploads returned distinct paths and that each path was attached to the intended File component. Compare their stats before running the flow."),
            ("The UI reports no valid preview.", "Open the JSON and look for a top-level stats object. The preview reader expects that shape. A different JSON report may still upload without producing the summary."),
            ("My table counts retries as extra tests.", "Group results under their parent test first. The two payment attempts belong to one test in the total."),
        ],
        challenge=(
            "Open Project/AI3X_004_API_Contract_Validator.md. Copy one of the ten valid sample users to an eleventh position. Set only that last user’s status to the number 7. "
            "The supplied Draft 4 schema lists ten entries under items. Which positions are checked?"
        ),
        solution=(
            "An items array assigns schemas by position. Here the first ten positions have schemas. No additionalItems rule restricts the eleventh user, so the change can slip through. "
            "Use the user object schema directly as items to check every position. The corrected version rejects the eleventh status because the contract requires a string. "
            "See JSON Schema Draft 4 validation, section 8.2, on array elements."
        ),
        teacher=(
            "Hide the retry history and show only that payment passed in A and failed in B. Ask whether that proves flakiness. "
            "Reveal both B failures. Investigate the change between builds and reproduce under matched conditions before assigning a cause."
        ),
    ),
    6: dict(
        outcome=(
            "Turn the coupon retry from Chapter 05 into a one-page teaching brief, a timed vertical video script, a seven-slide carousel and a short LinkedIn draft. Keep the evidence consistent across all three formats."
        ),
        setup=(
            "Open chapter_06_AI_Social_Media_Content_Creation/00_Hook_Story_Offer_Planning.md. "
            "Keep templates 02, 04 and 07 available for the Reel, carousel and LinkedIn post. "
            "A text editor and timer suffice. "
            "These drafts stay offline. Use only the anonymized example below for the captions."
        ),
        why=(
            "A hook earns attention. A story teaches through evidence. An offer asks for one action. "
            "The planning sheet breaks the story into problem, tension, turn and proof. "
            "For a tester, the proof may be one line of output. A caveat states what that line cannot establish. "
            "Choose the pace for each medium. "
            "Readers can pause over a table. Viewers need time to read each attempt before the frame changes."
        ),
        steps=[
            (
                "Plan from one observation",
                "Choose a specific reader and copy an observation from the sample report. Use the first failed attempt and the passing retry as your proof. "
                "Write a hook that raises a puzzle a tester can resolve. Then name the uncertainty. "
                "If the evidence only records a wait for a banner, avoid promising a fix for a slow application or a network problem.",
                """Reader    A tester reviewing a passing retry
Hook      What did the green retry hide?
Problem   The last result hides the first attempt.
Tension   The coupon test ended green after a timeout.
Turn      Open the results array.
Proof     Attempt 0 failed after a 5000 ms wait. Attempt 1 passed.
Caveat    The trace has not established a cause.
Offer     Check one retry in your own report.""",
                "A classmate can locate both attempts in result-two.json. The brief includes one request and identifies an open question."
            ),
            (
                "Time a short Reel",
                "Use a vertical 9 by 16 frame and start with a short text hook that works on mute. "
                "Read the opening aloud, briefly show each attempt and end with the action from your plan. "
                "Keep labels beside the evidence. Cover the narration and ask a partner to reconstruct what happened from the captions alone.",
                """0–1 s     TEXT     What did green hide?
1–3 s     VOICE    The coupon test passed. Eventually.
3–8 s     SCREEN   Attempt 0 → failed
          VOICE    It waited five seconds for a coupon banner.
8–13 s    SCREEN   Attempt 1 → passed
          VOICE    The retry passed. We still need the cause.
13–18 s   SCREEN   Open the attempt history
          VOICE    Check one retry in your own report.""",
                "The 18-second plan fits the 15–45 second range. Count four opening words and check that the failure appears before the pass."
            ),
            (
                "Storyboard the carousel",
                "Use template 04 to plan seven portrait slides in a 4 by 5 format. Put one point on each slide and let the reader discover the retry sequence in order. "
                "The technical slide can show a compact excerpt from the results array. "
                "Keep the last slide focused on one action. Test the slides by reading the headlines without any caption.",
                """1   What did the green retry hide?
2   The final result shows only the ending.
3   Open the coupon test in the report.
4   Attempt 0 timed out waiting for the banner.
5   Attempt 1 passed.
6   results → [failed, passed]    Cause still unknown.
7   Read the whole run. Check one retry in your report.""",
                "Slide one fits the eight-word headline limit. Slide six gives evidence. Slide seven asks for one action."
            ),
            (
                "Edit the written version",
                "Use the first two lines of the LinkedIn draft to pose the puzzle. Include the evidence in short paragraphs and finish with a specific question. "
                "Template 07 puts a ceiling of 280 words on the post. "
                "Treat this shorter classroom draft as a starting point. Compare the opening, proof and caveat across formats before adding any background.",
                """The coupon test finished green.
So why did I open the report?

The first attempt timed out waiting for a banner.
The retry passed. Both observations belong in the review.
I still need a trace to explain the delay.

PS  What did the first attempt of your last passing retry show?

#QA #Playwright #Testing #Automation #SoftwareTesting""",
                "Check for fewer than 280 words, one closing question, five hashtags and no invented cause."
            ),
        ],
        trouble=[
            ("My opening gives away the whole lesson.", "Keep the problem up front. Reveal the retry later. Ask what the audience expects next."),
            ("The video implies a platform outage.", "Describe the banner timeout. A failed wait alone cannot identify the failing component."),
            ("The last slide asks people to follow, share and comment.", "Return to the planning sheet and keep one practice task."),
        ],
        challenge=(
            "Rework the brief for the payment example. Build A passed once. Build B recorded two Gateway error 502 failures. "
            "Write a YouTube opening and choose what you would show in the evidence section of a longer article."
        ),
        solution=(
            "Try “Our payment check passed yesterday. Today both attempts report a gateway error. What changed between the builds?” "
            "Show a table with both builds and all three attempts. For Medium, use the honest caveats section to flag the missing environment comparison. "
            "For a blog, make the report comparison easy to find with a descriptive heading. The reader can now reproduce the observation without assuming a cause."
        ),
        teacher=(
            "Read the line “Retries fixed our checkout” and invite a correction. A precise answer is “The coupon check passed on retry, while the payment check failed twice.” "
            "Have students find the evidence for each half."
        ),
    ),
}
