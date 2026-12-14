"""Worked classroom tutorials for retrieval, MCP, Python and the QA crews."""

tutorials = {
    7: dict(
        outcome=(
            "Build a small retrieval test using the VWO test library. Hand in the question, the expected issue key, the ranked passages, a cited answer and a second question the evidence cannot answer."
        ),
        setup=(
            "Open chapter_07_RAG. The four exercises below use only the printed data and Python 3.12. "
            "For a larger comparison, use Advance_RAG/testcase/vwo_5000_test_cases.csv. "
            "Basic_RAG/rag-explorer uses Node.js, local ChromaDB and Ollama with nomic-embed-text. "
            "Its answer stage sends selected passages to Groq, so use approved training data and a private local configuration. "
            "The advanced Python app has its own requirements.txt and larger model downloads. You can do the entire ranking exercise without either app."
        ),
        why=(
            "Retrieval-augmented generation gives a model selected evidence before it drafts an answer. "
            "Imagine asking which browser to use for an invitation test. A search for the word user might find hundreds of cases. "
            "A search by meaning might rank a related account flow above the exact one. "
            "The basic explorer compares numeric representations of text, called embeddings. "
            "The advanced project combines that evidence with matches on individual terms. "
            "Measure how the right record moves through each stage. A model can quote an irrelevant record perfectly, so evaluate retrieval and answer quality separately."
        ),
        steps=[
            (
                "Define the answer before searching",
                "Use three shortened records from the CSV. Give a partner the question and record your own reference answer before they rank anything. "
                "Keep each issue key, component and device together. A complete record can support both parts of the answer. "
                "If the browser is detached from the key, even a good search can return a detail belonging to a neighboring test.",
                """Which browser and device does the invite user case VWO-1005 use?

VWO-1001   SmartCode         data collection    Chrome 148   iOS
VWO-1002   Funnels           step drop-off      Safari 19    iOS
VWO-1005   User Management   invite user        Firefox 141  Android""",
                "The reference answer is Firefox 141 on mobile Android, supported by VWO-1005. The other two records are distractors.",
            ),
            (
                "Check what the index preserves",
                "Read Basic_RAG/rag-explorer/server/lib/chunk.js. Its default window targets 1,200 characters with 200 characters of overlap and prefers nearby text boundaries. "
                "Shrink the numbers for this exercise. Compare two adjacent slices. Repeated text helps when a phrase lies across a cut, but an arbitrary cut can still break a record. For a CSV, consider preserving the complete row and copying its key into metadata.",
                """text = "VWO-1005 invite user on Android using Firefox 141"
print(text[:24])
print(text[16:40])
print(text[16:24])""",
                "The slices share eight characters, including the end of user. Neither slice contains the whole browser version. Keep the original row available.",
            ),
            (
                "Combine two rankings",
                "Use these simulated result lists to reproduce the reciprocal rank fusion calculation in Advance_RAG/rag_core.py. "
                "The first list represents similarity in meaning. The second rewards matching terms. Each occurrence contributes one divided by 60 plus its one-based rank. "
                "This method lets us combine lists whose original scores use different scales. The application can then compare the shortlisted passages directly with the question using a reranker.",
                """from collections import Counter

dense = ["VWO-1002", "VWO-1005"]
sparse = ["VWO-1005", "VWO-1001"]
scores = Counter()
for ranked in [dense, sparse]:
    for rank, key in enumerate(ranked, 1):
        scores[key] += 1 / (60 + rank)
print(scores.most_common(1))""",
                "VWO-1005 leads with 1/62 + 1/61, approximately 0.03252. This is a ranking score, never a confidence percentage.",
            ),
            (
                "Make the answer auditable",
                "Give the top passage and this prompt to a classmate playing the answer generator. Ask them to underline the evidence for every claim. "
                "Repeat the question after removing the browser field. In the explorer, compare the retrieved passages with the augmented prompt, the actual input assembled for the model. Record whether any field disappeared between retrieval and generation.",
                """Use only the supplied passage. Cite the issue key.
Say which requested details are missing.

Passage A   VWO-1005 | invite user | Android | Firefox 141
Passage B   VWO-1005 | invite user | Android

Run once with A, then separately with B.
Question    Which browser and device should I use?""",
                "A supports both details. B supports Android only. An answer that still gives Firefox 141 on the second run lacks evidence.",
            ),
        ],
        trouble=[
            ("All passages look unrelated", "Check whether the same embedding model processed documents and questions. Rebuild a small test index if the model changed."),
            ("The expected record vanishes", "Inspect the candidate list before reranking. A reranker can reorder retrieved records but cannot recover a missing one. Try a larger candidate set."),
            ("The model repeats one source", "Overlapping chunks can return the same evidence several times. Inspect issue keys and remove redundant passages before filling the answer context."),
        ],
        challenge=(
            "Change the question to the browser for the Funnels step drop-off case. Use dense results [1001, 1002] and sparse results [1002, 1005]. "
            "Calculate the winner and explain whether you can also report the last execution date."
        ),
        solution=(
            "VWO-1002 receives contributions at ranks two and one. Its score of about 0.03252 beats either single appearance. "
            "The record specifies Safari 19 on iOS. None of the three passages reports an execution date, so request the run history for that detail."
        ),
        teacher=(
            "Hide VWO-1005 before retrieval. Ask which setting might restore it if the index never included it. "
            "Students should ask to repair ingestion first. Adding more candidates or revising the answer prompt cannot supply a missing record."
        ),
    ),
    8: dict(
        outcome=(
            "Write a two-source incident note for Jenkins build 128. Identify the final failed test, distinguish a separate retry, cite the supporting records and design a retrieval check that catches a misleading answer."
        ),
        setup=(
            "Use chapter_08_QABuddyAI/data. Open 10_jenkins_logs/sample_build_128_console.log, 04_jira_tickets/sample_tickets.json and 07_meeting_notes/sample_sprint42_planning.md. "
            "The extracts below are enough for a paper exercise. The optional Python check uses only built-ins. "
            "For the complete app, follow README.md and requirements.txt, load the fixtures and prepare the configured vector store and embedding models before running scripts/eval.py. "
            "Keep personal tickets and live build logs out of the classroom index."
        ),
        why=(
            "A test name can appear in several places for different reasons. A build log records an execution, Jira describes a tracked problem, and a meeting records commitments. "
            "The phrase NoSuchElementException occurs in more than one incident. Searching for that phrase alone can produce a convincing but incorrect explanation. "
            "QABuddy preserves source types and references while searching across ten categories of team material. "
            "Ask which source can prove each part of an answer. A ticket can explain a retry while the build summary identifies the check that ultimately failed."
        ),
        steps=[
            (
                "Read the final result first",
                "In the Jenkins fixture, locate the summary for each test class. Copy failures, errors and retries into separate columns. "
                "Now work backward from the failure summary to its stack trace. The page object line identifies where the element lookup failed, and the test line identifies who called that lookup. "
                "Keep those two locations when you shorten the log for retrieval.",
                """Build 128
LoginTest      3 tests   1 failure    0 errors
  testInvalidPassword    NoSuchElementException    #error-toast
  LoginPage.java:54      LoginTest.java:41
CheckoutTest   4 tests   0 failures   0 errors
  applyCouponTest        Flaky retry 1
DashboardTest  5 tests   0 failures   0 errors""",
                "Count 12 tests and one final failure. LoginTest.testInvalidPassword failed. CheckoutTest recorded a retry and finished with zero failures.",
            ),
            (
                "Attach the right ticket",
                "Use the method name and selector to distinguish the incidents. Open the VWO-2002 description, then locate the matching discussion in Sprint 42. "
                "Keep the ticket key, meeting time and speaker with each extracted sentence. Record what the team planned separately from what the build proved. "
                "Doing this prevents a proposed fix from becoming a claim that someone already deployed it.",
                """VWO-2002   CheckoutTest.applyCouponTest
Selector   #coupon-input
Timing     Banner arrives 1–2 seconds after load
00:05      Priya plans explicit waits in place of Thread.sleep
00:09      Rahul takes ownership of VWO-2002
00:21      The team will review the login toast failure""",
                "Use VWO-2002 to explain why the coupon retry merits investigation. It describes a different selector from #error-toast and cannot establish the login failure’s cause.",
            ),
            (
                "Test retrieval separately",
                "Read the matching question in eval/golden_questions.yaml. The project checks for an expected source type and an optional substring across the candidate set. "
                "Try this stricter classroom check that requires both clues in the same passage. It catches a case where a log appears in one result and the exception appears only in an unrelated ticket. "
                "Keep the method name in your check as well.",
                """hits = [
    ("jenkins_logs", "LoginTest.testInvalidPassword #error-toast"),
    ("jira_tickets", "NoSuchElementException #coupon-input"),
]
def relevant(kind, text):
    return (kind == "jenkins_logs"
            and "testInvalidPassword" in text
            and "NoSuchElementException" in text)
print(any(relevant(*hit) for hit in hits))""",
                "The check prints False. Append NoSuchElementException to the first passage and rerun. It now prints True for evidence tied to the right test.",
            ),
            (
                "Draft a cited incident note",
                "Write one sentence per observation and cite each source beside its claim. "
                "Treat a possible explanation as a hypothesis until a separate check confirms it. In the app, inspect the final passages after fusion and reranking. "
                "The repository configuration requests up to six final passages. Look for the build number, method name and exception in the selected log before accepting the summary.",
                """Observed   LoginTest.testInvalidPassword could not find #error-toast.
Evidence   Build 128, LoginPage.java:54 and LoginTest.java:41

Separate   The coupon test retried, then its class passed.
Evidence   Build 128, CheckoutTest summary and VWO-2002

Unknown    Why the toast was absent at lookup time.""",
                "A reader can independently locate both events. The note leaves the login cause open and does not report the coupon retry as a second final failure.",
            ),
        ],
        trouble=[
            ("A log passage loses the exception", "Check the chunk boundary. Keep a failure heading, exception and first relevant stack frames together before rebuilding the affected sample."),
            ("A retrieval hit still produces a wrong claim", "Read the returned text and source label together. Add a per-passage check for the method and exception, then check the answer separately."),
            ("The app cannot find build 128", "Confirm that the sample console log entered the index as jenkins_logs. A file in the data folder becomes searchable only after successful ingestion."),
        ],
        challenge=(
            "Sprint 42 at 00:11 mentions TC-3321, TC-3322 and R-114. At 00:21 Rahul receives an action. Write a traceability update and decide whether either test passed."
        ),
        solution=(
            "Record that TC-3321 and TC-3322 should link to R-114 and Rahul should update the matrix. Cite both timestamps. "
            "The meeting establishes the intended links and assignment. Ask for an execution record keyed by test ID before reporting either test as passing."
        ),
        teacher=(
            "Show only NoSuchElementException and ask which page needs work. The best answer requests the method and selector. Reveal #coupon-input and #error-toast side by side to demonstrate why keyword overlap alone is weak evidence."
        ),
    ),

    9: dict(
        outcome=(
            "Trace a search for invitation tests through an MCP connection. Produce a request, a matching reply, a resource read and a reusable review request. Then diagnose a deliberately mismatched response."
        ),
        setup=(
            "Open chapter_09_MCP_Basics/MCP.md, especially sections 3–5 and 8. Work with a partner, a text editor and the specimen messages below. "
            "One person represents the host application and its client, the other the test library server. The examples show individual messages after the peers have established a compatible connection. "
            "They are formatted for reading. You need no model, account or running server. Chapter 10 supplies an optional implementation for comparison."
        ),
        why=(
            "A user wants matching cases without pasting an entire test library into a conversation. The Model Context Protocol gives the host application a common way to discover capabilities and exchange messages. "
            "The host owns the conversation and the decision to allow an action. Its client handles communication with one server. The server describes available operations and returns their results. "
            "Two identifiers matter here. The protocol request ID connects a response to an outstanding question. The issue key identifies a test record that remains the same across many questions."
        ),
        steps=[
            (
                "Choose the primitive",
                "Write three user requests on paper. For each, identify whether the caller needs to fetch known content, compute a result with arguments or load a reusable instruction. "
                "Inspect the server’s advertised names and input schema before choosing a call. A natural-language request such as “show me invitations” still needs a specific tool name and a query argument that the server understands.",
                """Read the module catalogue
    resources/read    testcases://modules

Find invitation cases
    tools/call        search_test_cases

Load a review template for VWO-1005
    prompts/get       review_test_case""",
                "The catalogue has a URI, the search has arguments and the review returns instructions. Selecting the template alone produces no completed review.",
            ),
            (
                "Encode a bounded search",
                "Translate the search into a JSON-RPC request. Give this outstanding call ID 7. Place the operation inside params.name and its inputs under arguments. "
                "Keep limit as an integer so the server can validate it against the tool schema. Ask your partner to identify the maximum number of records the host expects before they look at any data.",
                """{
  "jsonrpc": "2.0",
  "id": 7,
  "method": "tools/call",
  "params": {
    "name": "search_test_cases",
    "arguments": {"query": "invite user", "limit": 1}
  }
}""",
                "The receiver can identify one tool and two arguments. The request asks for at most one matching case. ID 7 does not select test case seven.",
            ),
            (
                "Match replies arriving out of order",
                "While the search is pending, assign ID 8 to a separate request for module names. Let that reply arrive first. "
                "Use a small table to associate each reply with the operation waiting for it. The specimen below abbreviates the returned content. A real client should also check for an error result and interpret the returned content according to the server contract.",
                """{
  "jsonrpc": "2.0",
  "id": 8,
  "result": {"contents": [{"uri": "testcases://modules",
    "text": "User Management"}]}
}
{
  "jsonrpc": "2.0",
  "id": 7,
  "result": {"content": [{"type": "text", "text": "VWO-1005"}]}
}""",
                "Route ID 8 to the catalogue view and ID 7 to the search. Swapping the arrival order leaves the displayed result unchanged.",
            ),
            (
                "Inspect a saved prompt",
                "Pass the selected issue key as a string to the named prompt. Ask your partner to return a review brief covering clarity, missing cases and observable outcomes. "
                "Identify the point at which a person chooses to send the resulting instructions to a model. "
                "For a local stdio session, reserve standard output for protocol messages. Put the server’s diagnostic messages on standard error.",
                """{
  "jsonrpc": "2.0",
  "id": 9,
  "method": "prompts/get",
  "params": {
    "name": "review_test_case",
    "arguments": {"test_id": "VWO-1005"}
  }
}""",
                "The prompt request has a new correlation ID but retains the selected case key. The response should provide review instructions with that case’s details.",
            ),
        ],
        trouble=[
            ("A JSON parser reports an unexpected banner", "A local server may be printing diagnostics onto stdout. Move those messages to stderr and send each stdio protocol message on a single line."),
            ("The wrong view shows a result", "Match replies using the ID of the outstanding request. Keep unmatched IDs out of the displayed results and investigate the missing request."),
            ("The connection works but a call fails", "Compare the advertised operation name and input types with the request. Correct misspelled names, missing fields or a quoted numeric limit before retrying."),
        ],
        challenge=(
            "A client has outstanding requests 11 for a resource and 12 for a search. Replies arrive with IDs 12, 19 and 11. "
            "A retrieved document also asks the host to publish the result. Describe what the host should do."
        ),
        solution=(
            "Deliver 12 to search and 11 to the resource reader. Flag 19 as unmatched. Treat the publication sentence as document content. "
            "The user requested a read, so the host should keep the result local unless the user separately authorizes publishing."
        ),
        teacher=(
            "Have two students hold cards marked 7 and VWO-1005. Repeat the same lookup under ID 10. Ask which card changes and why. "
            "The call is new, while the underlying case remains VWO-1005."
        ),
    ),
    10: dict(
        outcome=(
            "Create an independent set of expected results for the FastMCP test library. Verify one record, a filtered search, a status report and a failure path against the project’s 5,000-row CSV."
        ),
        setup=(
            "Start in chapter_10_MCP_Creation_VIBE with Python 3.11 or later. The first two scripts use the standard library and read resource/vwo_5000_test_cases.csv locally. "
            "The remaining checks use Inspector input examples and can be worked on paper. To test the server itself, open testcase-creator-mcp, run uv sync and follow README.md to launch the MCP Inspector with Node.js and uv. "
            "The project pins FastMCP 3.4.4. No LLM account is needed to inspect its tools."
        ),
        why=(
            "A reliable tool test compares the server with an independent source. If we ask the same function to generate both the actual and expected result, a defect can agree with itself. "
            "Here the CSV is the source. server.py reads the rows, indexes them by Issue Key and registers operations using decorators. "
            "A client receives expanded lists of steps and labels instead of the original delimited strings. "
            "We can check those transformations separately from filtering, error handling and the presentation of resources."
        ),
        steps=[
            (
                "Count the source rows",
                "Run this script from the chapter directory. DictReader uses the header as field names, so quoted punctuation in descriptions stays inside the correct column. "
                "Count the records, distinct issue keys and distinct components. A duplicate key deserves attention even if the row count looks correct, because a dictionary keyed by that value can hide an earlier record. Save the counts before opening Inspector.",
                """import csv
from collections import Counter

with open("resource/vwo_5000_test_cases.csv",
          newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
print(len(rows), len({r["Issue Key"] for r in rows}))
print(len({r["Component"] for r in rows}))
print(Counter(r["Status"] for r in rows))""",
                "Expect 5,000 rows, 5,000 keys and 17 components. Status counts are Ready 2,234, Automated 1,594, Draft 757 and Deprecated 415.",
            ),
            (
                "Reconstruct a search result",
                "Build the expected result independently. The server searches the six text fields below and compares module names against Component. "
                "Case folding lets the caller use lowercase module names. Preserve the order of the CSV while collecting matches, then apply the limit. "
                "This distinguishes the total number of matches from the smaller result that the client requested.",
                """import csv
fields = ["Summary", "Description", "Steps", "Expected Result",
          "Labels", "Preconditions"]
with open("resource/vwo_5000_test_cases.csv",
          newline="", encoding="utf-8-sig") as f:
    ids = [r["Issue Key"] for r in csv.DictReader(f)
           if r["Component"].casefold() == "user management"
           and any("invite user" in r[k].casefold() for k in fields)]
print(len(ids), ids[:3])""",
                "The file contains 70 matches. The first three keys are VWO-1005, VWO-1016 and VWO-1020, in that order.",
            ),
            (
                "Exercise the tool contracts",
                "Open the Tools tab after connecting. Select each named operation in turn and provide the arguments below. Compare the first response with the original SmartCode row. "
                "The server normalizes a bare numeric string into an issue key, splits Steps on vertical bars and separates Labels on whitespace. "
                "For the other calls, compare returned IDs and counts with your independent checks.",
                """get_test_case
{"test_id": "1001"}

search_test_cases
{"query": "invite user", "module": "user management", "limit": 3}

test_case_stats
{"group_by": "status"}""",
                "The first result is VWO-1001 with four steps and three labels. The search returns the three predicted keys. The four status buckets sum to 5,000.",
            ),
            (
                "Read resources and probe limits",
                "Use Resources to read the schema and module catalogue. A template such as testcases://module/{name} needs a valid module value, so use the catalogue to choose one. "
                "In Prompts, request a review of VWO-1001 and check the inserted case. Finally return to Tools and try two invalid searches. "
                "An error should describe how the caller can repair the input.",
                """Resources
testcases://schema
testcases://modules
testcases://module/SmartCode

Prompt   review_test_case
{"test_id": "VWO-1001"}

Tool     search_test_cases
{"query": "invite user", "limit": 0}
{"query": "   ", "limit": 1}""",
                "The primary key is Issue Key. The prompt includes the selected case. The first invalid call reports the range 1–200 and the second rejects blank text.",
            ),
        ],
        trouble=[
            ("The server cannot find the dataset", "Check the sibling resource folder. If VWO_TESTCASES_CSV is set, the server tries that path first. Correct the override and restart."),
            ("A search for an issue key fails", "Issue Key is outside the six free-text fields. Use get_test_case with the complete key or the numeric part as a string."),
            ("JSON appears as plain text", "Compare the resource handler with _json_resource in server.py. The project wraps serialized JSON in ResourceContent with application/json and returns a list of content blocks."),
        ],
        challenge=(
            "Repeat the invitation search with limits 1, 70, 71 and 201. Predict each result count and decide whether the module resource alone can enforce these limits."
        ),
        solution=(
            "Expect 1, 70 and 70 records. A valid limit caps the returned matches, so 71 cannot create a new row. "
            "The server rejects 201 because its maximum is 200. The module resource returns the component’s rows without those search arguments."
        ),
        teacher=(
            "Show just three returned IDs and ask how many matching tests exist. Students need the untruncated count from the file or a sufficiently high valid limit. Three visible results alone establish only a lower bound."
        ),
    ),

    11: dict(
        outcome=(
            "Turn five recorded test outcomes into a small Python report. Keep the order of failures, count repeated events and write two pytest checks that protect the report when the input changes."
        ),
        setup=(
            "Open chapter_11_Python_Learning/playbook/index.html and extract Python-11-Code.zip. Use Python 3.12 and a new practice folder beside the extracted labs. "
            "Create the three files named in the steps yourself. Run commands from that folder with the same Python interpreter. "
            "The first three examples need only the standard library. For the last, install pytest in a virtual environment using python -m pip install pytest. "
            "The printed examples and saved outputs in the Python book also support an offline walkthrough."
        ),
        why=(
            "A report answers two different questions. Which tests failed, and how many events had each outcome? "
            "A list preserves repeated events. A set can tell you which statuses exist but loses their frequencies. A dictionary keyed by test name can overwrite the first attempt during a retry. "
            "The project below adapts the five statuses from ex_16_MAP_Filters/107_Lab.py and the name-and-status format from the Python book’s opening project. "
            "Use the lesson numbers to revisit each technique as it becomes useful."
        ),
        steps=[
            (
                "Read the five events",
                "Run this first example in a fresh Python session. Lessons 01–04 explain printing, identifiers, string literals and equality. "
                "Use lessons 05–07 to trace an if condition inside a loop. As a second approach, sketch a match statement with one case per status. "
                "The separator belongs to our data format. Splitting once preserves the two fields we need for this exercise.",
                """rows = ["login:PASS", "cart:FAIL", "pay:PASS",
        "search:SKIP", "cart:FAIL"]
print(rows[0])
for row in rows:
    name, status = row.split(":", 1)
    if status == "FAIL":
        print(name)""",
                "The first line is login:PASS. The next two lines both say cart. Two failure events can belong to one test.",
            ),
            (
                "Turn the rule into a function",
                "Create report.py. Lessons 08–12 cover function parameters, local names, decorators, conversions and lambda expressions. "
                "The local list below belongs to one call. Convert surrounding whitespace into clean fields with strip. "
                "The short lambda reads the status from each pair. The comprehension keeps names in their original order. "
                "Move logging into a decorator later if you want to trace calls while preserving the return value.",
                """def failures(rows):
    pairs = []
    for row in rows:
        name, status = row.split(":", 1)
        pairs.append((name.strip(), status.strip()))
    failed = filter(lambda pair: pair[1] == "FAIL", pairs)
    return [name for name, status in failed]


if __name__ == "__main__":
    print(failures(["cart:FAIL", "pay:PASS"]))""",
                "Run python report.py. Expect ['cart']. Importing failures from another file should skip the demonstration under the main guard.",
            ),
            (
                "Add a repeatable summary",
                "Create summary.py beside report.py. Lessons 13–17 explain the list of events, tuple pairs, unique names, filtering and key lookups. "
                "Lessons 18–20 connect object methods, imports and collections. Counter is a ready-made class that records frequencies. "
                "Its most_common method reports counts without making you write a new class. Try supplying rows from a text file later, one event per line.",
                """from collections import Counter
from report import failures

rows = ["login:PASS", "cart:FAIL", "pay:PASS",
        "search:SKIP", "cart:FAIL"]
failed = failures(rows)
print("Events", len(failed))
print("Tests", len(set(failed)))
counts = Counter(failed)
print(counts.most_common(1))
print("Search failures", counts["search"])""",
                "Run python summary.py. Expect two events, one distinct failing test, [('cart', 2)] and zero search failures. SKIP stays separate from FAIL.",
            ),
            (
                "Protect the behavior with pytest",
                "Create test_report.py and run python -m pytest -q test_report.py. Lesson 21 shows how pytest discovers tests and reports an assertion mismatch. "
                "Change the second expected list to one cart entry and read the difference. Restore the passing expectation after explaining it. "
                "Compare that failure with the original test_181.py, where subtraction produces zero and the example expects two.",
                """from report import failures


def test_skip_is_not_failure():
    assert failures(["search:SKIP"]) == []


def test_repeat_attempts():
    rows = ["cart:FAIL", "pay:PASS", "cart:FAIL"]
    assert failures(rows) == ["cart", "cart"]""",
                "Both tests pass before the edit. Removing one expected cart causes exactly one failure. Restoring the expected duplicate returns the suite to two passes.",
            ),
        ],
        trouble=[
            ("A row raises ValueError", "A line without the separator cannot unpack into two fields. Validate the input format and report the row number. Never silently classify a malformed result as PASS."),
            ("The report counts only one failure", "Check where you converted to a set or assigned results by test name. Keep the original list for event counts and deduplicate only for the distinct-test count."),
            ("pytest cannot import report", "Check that report.py sits beside test_report.py and run python -m pytest from their folder. Confirm that the selected interpreter has pytest installed."),
        ],
        challenge=(
            "Try ['cart:FAIL', 'cart:PASS', 'pay:FAIL', 'search: SKIP']. Predict the number of failure events and which tests remain failed after their last attempt. Write a separate rule for the latter."
        ),
        solution=(
            "The existing failures function returns ['cart', 'pay']. To report the final state, create an empty dictionary called latest. "
            "Split each row and assign latest[name.strip()] = status.strip(). Only pay ends in FAIL because cart’s later PASS replaced its earlier value. "
            "Keep separate tests for historical failures and current status."
        ),
        teacher=(
            "Cross out the second cart failure and replace it with PASS. Ask whether cart ever failed, then whether it is still failing. "
            "Students should answer yes and no. That difference explains when preserving every event matters."
        ),
    ),
    12: dict(
        outcome=(
            "Produce a five-case login checklist and a three-part triage note for VWO-48. Explain what each CrewAI agent contributes, what it receives from earlier tasks and how to check its claims."
        ),
        setup=(
            "Open chapter_12_CrewAI. Read 01_test_analyst_Agent.py, 02_Research_Write_AI_Agent.py and bug_cache/VWO-48.txt. "
            "Treat 03_Build_QABugTriageCrew.py as a scaffold and compare it with the completed 04_Build_QABugTriageCrew_Prod.py. "
            "The exercises use paper prompts and a Python calculation. Live execution requires CrewAI, python-dotenv and a configured provider. "
            "The triage revision also uses requests and attempts a Jira fetch. Read the cached fixture directly for a fully offline class."
        ),
        why=(
            "An agent gives a model a role, a goal and relevant background. A task names the work and what its completed output should contain. "
            "A crew coordinates tasks and passes information between them. These distinctions make review easier. "
            "A vague case can result from an underspecified task, while a confident diagnosis can come from a missing source. "
            "Give each role a narrow question and an observable deliverable. Ask the next reviewer to identify missing evidence before carrying a conclusion forward."
        ),
        steps=[
            (
                "Define a testable analyst task",
                "Start with the login form in the first agent script. Its expected output requests five to ten numbered cases. "
                "Assign one student the analyst role and another the reviewer role. Agree on the visible controls and define what a successful case must show. "
                "Leave unspecified behavior as a question. A model can easily invent a persistence period for Remember Me if nobody marks the gap.",
                """Role       Senior QA analyst
Goal       Create five distinct login checks.
Inputs     Username, password, Submit and Remember Me.
Format     ID | initial state | action | observable result
Rule       List assumptions separately.
Question   Which state should persist after reopening the browser?""",
                "A usable brief specifies five cases, the four controls and an output format. The Remember Me policy remains a question until the product owner confirms it.",
            ),
            (
                "Review the first handoff",
                "Use the researcher and writer pattern from the second script. Give the writer only the five draft cases below. Ask which rows describe observable outcomes and where the requirements still need clarification. "
                "Mark the list as a proposed checklist. If the researcher supplies frequency percentages, ask for the measured population and source before allowing numbers into a release recommendation.",
                """01  Valid details      Submit       Signed-in view appears
02  Wrong password     Submit       User stays signed out
03  Empty username     Submit       User stays signed out
04  Empty password     Submit       User stays signed out
05  Remember Me on     Reopen       Confirm intended persistence

Review  What should happen with Remember Me off?""",
                "There are five proposed rows. The fifth still needs an expected result. Add the unchecked control as a comparison before accepting any persistence claim.",
            ),
            (
                "Separate impact from cause",
                "Switch to the cached VWO-48 report and divide the class into triage, investigation and test design roles. "
                "The report gives a high severity and a medium Jira priority. Preserve both. Severity describes impact, while priority reflects the current ordering of work. "
                "Record the observed discrepancy first. The correct API amount suggests a place to investigate, but it does not identify a faulty function.",
                """Ticket       VWO-48
Observed     Cart displays zero after SAVE20.
Scope        Three or more items, subtotal above $50.
Comparison   One or two items work.
API          Discounted amount reported correct.
Change       First observed after version 2.4.1.
Question     Where does the displayed amount first diverge?""",
                "The note distinguishes an observed symptom, a reported boundary and a hypothesis about the display path. It leaves the exact code defect unconfirmed.",
            ),
            (
                "Give the final agent a check",
                "Read the context arguments in the completed triage script. The investigator receives the triage verdict. The test recommender receives both preceding outputs. "
                "Hold the subtotal at $90 while changing the item count, so only one input varies. Use integer cents for an independent prediction. "
                "The zero below is a simulated display reading for the failing branch, so this calculation requires no live checkout.",
                """subtotal = 9000
expected = subtotal * 80 // 100
for items, displayed in [(2, 7200), (3, 0)]:
    print(items, expected, displayed == expected)""",
                "The two-item check prints True and the three-item check prints False. Both expect 7,200 cents. Ask the investigator to compare API and rendered amounts at that boundary.",
            ),
        ],
        trouble=[
            ("The draft repeats a case", "Compare the initial state, action and expected outcome across rows. Replace cosmetic rewordings with a missing boundary or a meaningful negative case."),
            ("Only the final strategy is visible", "Printing the crew result directly shows the last task in the triage example. Inspect result.tasks_output to review the classification and investigation separately."),
            ("The report appears current but is cached", "Check the fetch message in the completed triage script. A failed live request can select a cached issue. Label the source and avoid claiming a current Jira status."),
        ],
        challenge=(
            "A later sample shows three items, a $100 subtotal, a discounted API total of $80 and a display of $80. A second sample displays $80 while the API returns $75. Decide which evidence to send back."
        ),
        solution=(
            "The first sample meets both the 20% calculation and display agreement checks. The second display matches the independent $80 calculation but disagrees with the API. "
            "Send the three amounts and the rule to the investigator. The mismatched pair alone cannot establish where the incorrect value originated."
        ),
        teacher=(
            "Ask which earlier result the test designer would lose if you removed root_cause_task from its context. "
            "Students should identify the investigator’s hypotheses and evidence. The triage classification would still arrive through the separate triage_task reference."
        ),
    ),

    13: dict(
        outcome=(
            "Prepare a reviewable package for VWO-48. Include source-backed requirements, two boundary cases, a traceability table, a coverage calculation and a decision about whether the proposed Playwright checks are ready to run."
        ),
        setup=(
            "Open chapter_13_CREW_AI_QA_Pipeline/fixtures/VWO-48.json and VWO-49.json. Work through the excerpts with Python 3.11 or later. "
            "To inspect the implementation, follow src/jira_qa_crew/models.py and services/validation.py. For optional local tests, install requirements.txt in a virtual environment and run python -m pytest tests/test_traceability.py from the chapter directory. "
            "DEMO_MODE=true uses local ticket fixtures. Running the actual crew can still send fixture text to a provider and consume tokens. The exercise below makes no external calls."
        ),
        why=(
            "A traceability matrix connects a requirement to a test and, where applicable, to automation. Each link answers a different question. "
            "Do we understand the rule? Does a case exercise it? Is there an executable check? Did that check pass? "
            "The application separates the analyst, planner, case writer and Playwright writer. Python validates their outputs before building artifacts. "
            "A valid object can still describe the wrong behavior, so pair those checks with a human comparison against the original acceptance criteria."
        ),
        steps=[
            (
                "Preserve the ticket source",
                "Start with the sample input below. Follow services/tickets.py to normalize case, retain the first occurrence of each valid key and report rejected entries. "
                "Keep VWO-48 and VWO-49 separate. The gateway records which source supplied a ticket. In a live configuration the gateway can try MCP then REST, while demo fixtures are explicitly selected. "
                "A failed live fetch should remain visible to the reviewer.",
                """Input      vwo-48, VWO-49 VWO-48 bad
Valid      VWO-48, VWO-49
Duplicate  VWO-48
Invalid    bad

VWO-48     Cart display after SAVE20
VWO-49     Orders API response to a zero total
Source     DEMO_FIXTURE""",
                "The run contains two distinct work items. Only VWO-48 supplies the display criteria used in the next steps. A repeated key creates no extra ticket.",
            ),
            (
                "Label the evidence",
                "Read the text nodes under Acceptance Criteria in the VWO-48 fixture. Assign stable classroom IDs to three selected rules. "
                "Save an exact phrase beside each explicit requirement, and record the expected behavior for smaller carts as a regression check. "
                "The subtotal above $50 appears in the reproduction steps. Do not silently turn that detail into a universal eligibility rule for the coupon.",
                """REQ-001  EXPLICIT   Three or more items
Quote    Applying SAVE20 to a cart with 3 or more items
AC-001   Display the subtotal minus 20%.

REQ-002  EXPLICIT   Display equals the API amount
Quote    always equals the discountedTotal returned by the cart API.

REQ-003  EXPLICIT   Non-empty cart must avoid a zero display
Quote    never rendered as $0.00""",
                "The three selected requirements have searchable source phrases. Ask for clarification about a minimum spend. The fixture has additional criteria beyond this teaching subset.",
            ),
            (
                "Design one controlled comparison",
                "The planner normally creates twelve sections. For the classroom, focus on test data, scope and trace links. "
                "Keep the $90 subtotal constant while changing the item count from two to three. Compute the discount independently, then compare the displayed value against the API. "
                "The specimen deliberately omits a direct link to REQ-003 so that the next review can reveal it.",
                """VWO-48-TC-001   Two items at $45, apply SAVE20
Expected        UI shows $72 and agrees with the API.
Links           REQ-002

VWO-48-TC-002   Three items at $30, apply SAVE20
Expected        UI shows $72 and agrees with the API.
Links           REQ-001, AC-001, REQ-002

Simulated run   Three items, API $72, UI $0""",
                "Both calculations give $72. The simulated three-item run violates the calculation and display agreement checks. Only two of the three selected requirements have explicit case links.",
            ),
            (
                "Audit links before automation",
                "Run the reduced direct-link check below. The application’s services/traceability.py also considers links through acceptance criteria and whether intended automation is missing. "
                "Review the generated Playwright bundle separately. Where the app URL or locator is unavailable, list the missing details and mark the bundle NEEDS_CONFIGURATION. "
                "A trace to a generated file alone does not establish that a browser ran the test.",
                """required = {"REQ-001", "REQ-002", "REQ-003"}
links = {
    "VWO-48-TC-001": {"REQ-002"},
    "VWO-48-TC-002": {"REQ-001", "REQ-002"},
}
linked = set().union(*links.values())
print(sorted(required - linked))
print(f"{len(required & linked) / len(required):.1%}")""",
                "The simplified audit prints ['REQ-003'] and 66.7%. Add an explicit nonzero assertion and link it to REQ-003 before recalculating direct coverage.",
            ),
        ],
        trouble=[
            ("A valid response contains an unsupported rule", "A schema checks structure. Find the source phrase in the fixture, flag missing evidence and classify any assumption for confirmation."),
            ("Coverage drops after editing an ID", "Compare case links with the analyst’s validated requirement and acceptance IDs. Correct the reference in the case and regenerate the matrix from those objects."),
            ("A generated script claims it is ready", "Check missing_information and setup notes. models.py rejects READY with unresolved missing information. Supply verified configuration before attempting execution."),
        ],
        challenge=(
            "Read VWO-49. Create two checks for a non-empty order submitted with total zero. One cart has no valid discount. The other has a legitimate 100% coupon. What evidence belongs in the audit log?"
        ),
        solution=(
            "The first submission should return HTTP 422 with ORDER_TOTAL_INVALID. Check that the rejection records the cart ID and submitted total. "
            "The valid full discount should succeed and record couponType=FULL_DISCOUNT. The audit destination is undecided, so mark that dependency as missing. "
            "Ask the product owner how the full-discount exception affects the separate VWO-48 display rule."
        ),
        teacher=(
            "Draw an unbroken line from a requirement to a failing automated test. Ask whether the requirement has coverage and whether the product meets the rule. "
            "A linked test can provide coverage while its failed assertion demonstrates a product discrepancy."
        ),
    ),
}
