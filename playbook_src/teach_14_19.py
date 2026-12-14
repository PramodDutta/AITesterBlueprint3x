"""Read-along labs for evaluation, agents, graph workflows and the bonus app."""

tutorials = {
    14: dict(
        outcome=(
            "Build a scorecard for a support assistant. For one customer question you will "
            "record the source, the answer, the quality of retrieval and a release decision. "
            "A teammate should be able to reproduce every number."
        ),
        setup=(
            "Read chapter_14_LLM_Eval/README.md. Use paper or run each Python block separately "
            "with Python 3.12. The passages, replies and timings below form a small classroom "
            "dataset. You need no model or API key. The scoring rules are explicit so that "
            "two students can compare their judgments before trying an automated evaluator."
        ),
        why=(
            "Suppose you ask when a customer can request a return. A reply about how long a "
            "refund takes can contain accurate facts and still leave the customer stuck. "
            "Separate the user’s question, the approved reference, the passages actually "
            "retrieved and the model’s reply. Relevance concerns the question. Faithfulness "
            "concerns support from those passages. Correctness concerns agreement with the "
            "approved reference. A stale document can give a faithful answer that is wrong "
            "today. Keep a trace of the whole request, with separate timed spans for retrieval "
            "and generation, so you can locate the first mistake."
        ),
        steps=[
            (
                "Write a golden case",
                "Give the case a stable ID and a narrow question. Specify which facts a good "
                "answer must preserve. A reviewer should accept both “within thirty days of "
                "delivery” and “within 30 days after delivery”. Agree on the required facts "
                "before looking at model output. This prevents a confident answer from "
                "quietly changing the grading rule.",
                """Case       RET-01
Question   When can I return an ordinary item?
Scope      Standard policy, outside holiday extensions
Fact F1    The window is 30 days.
Fact F2    The clock starts at delivery.
Source R1  Ordinary items qualify within 30 days of delivery.
Source R2  A gift card cannot be returned.
Source R3  An example counts from delivery, not the order date.""",
                "Your reference has two independently checkable facts. A reply giving only "
                "“30 days” earns one of the two facts because the starting event is missing.",
            ),
            (
                "Measure the retrieved set",
                "Label the useful passages for RET-01 before running the search. R1 gives the "
                "rule and R3 clarifies its starting event. Imagine the search returns only R2 "
                "and R1. Compute plain precision and recall at two results. Count document "
                "IDs once. This exercise measures membership, so a change in ranking alone "
                "will leave both numbers unchanged.",
                """useful = {"R1", "R3"}
top_two = ["R2", "R1"]
hits = useful.intersection(top_two)
precision = len(hits) / len(top_two)
recall = len(hits) / len(useful)
print(sorted(hits), precision, recall)""",
                "Expect ['R1'] 0.5 0.5. One of two returned passages helps, and one of two "
                "useful passages was found. Returning R1 and R3 raises both fractions to 1.",
            ),
            (
                "Grade claims independently",
                "Read “Return it within 30 days of delivery. Pickup is free.” Mark each "
                "claim against R1 and R2, the passages the model saw. Record two supported "
                "claims and one unsupported claim. Also check whether both required facts "
                "survived. These labels are human judgments. The calculation below makes "
                "the consequences of those judgments visible.",
                """supported = [True, True, False]
required = {"days", "start"}
covered = {"days", "start"}
support = sum(supported) / len(supported)
coverage = len(required & covered) / len(required)
print(f"Support {support:.0%}, coverage {coverage:.0%}")
print("Accept" if support == coverage == 1 else "Review")""",
                "Expect 67% support, 100% coverage and Review. The answer mentions every "
                "required fact but invents a benefit that could change a customer’s decision.",
            ),
            (
                "Set a release rule",
                "Run the same question several times with the same source version. Preserve "
                "the individual verdicts and durations. For this classroom rule every answer "
                "must be supported and the nearest-rank 95th percentile must be at most "
                "1,500 milliseconds. Sort the timings and count ranks from one. A tiny sample "
                "illustrates the calculation but gives a weak estimate of long-term performance.",
                """from math import ceil

elapsed_ms = [690, 850, 940, 720, 1700]
accepted = [True, True, False, True, True]
rank = ceil(0.95 * len(elapsed_ms))
p95 = sorted(elapsed_ms)[rank - 1]
print(sum(accepted), p95)
print("Ship" if all(accepted) and p95 <= 1500 else "Hold")""",
                "Expect 4 accepted replies, a p95 of 1,700 ms and Hold. Improving speed alone "
                "cannot resolve the unsupported claim in run three.",
            ),
        ],
        trouble=[
            ("The wording changed and the test failed.",
             "Exact text comparison rejects paraphrases. Grade each required fact separately "
             "and reserve exact comparison for agreed fields such as a numeric duration."),
            ("Nothing useful was retrieved.",
             "Inspect the document IDs and filters before editing the prompt. For zero returned "
             "items, report an empty result and leave precision undefined to avoid division by zero."),
            ("Two graders disagree about pickup.",
             "Ask each grader to point to a supporting sentence. Record the disagreement and "
             "revise the rubric to distinguish an unsupported statement from an explicit contradiction."),
        ],
        challenge=(
            "A revised search returns R3 and R1. The assistant replies “You have 30 days "
            "from purchase.” Score retrieval, required-fact coverage and claim support. Decide "
            "which component to inspect next and propose a single regression case."
        ),
        solution=(
            "Precision and recall are both 1. The duration is right and the starting event "
            "is wrong, so coverage and support are each 1/2 under our two-claim rule. Inspect "
            "the prompt and reply generation because the retrieved text already gives the "
            "right event. Add a case with purchase on March 1 and delivery on March 8. Ask "
            "which event starts the clock and require March 8."
        ),
        teacher=(
            "Hide R3 and ask whether losing it guarantees a bad answer. R1 alone still "
            "supplies both facts. Retrieval recall falls while a correct answer remains "
            "possible. Ask a student to explain why both measurements belong on the scorecard."
        ),
    ),
    15: dict(
        outcome=(
            "Create a reproducible test around the chapter’s arithmetic example. Record "
            "the exact answer, the judge score and the assertion outcome separately, then "
            "explain a case where a highly relevant answer is still wrong."
        ),
        setup=(
            "Open chapter_15_DeepEval/test_01_Anwser_Relevancy.py. The spelling Anwser is "
            "part of the filename. Run the first three examples separately with ordinary "
            "Python 3.12. The last block is an optional live test. Use a disposable virtual "
            "environment, install deepeval and pytest, and follow Notes.md for an approved "
            "judge. Hosted grading can incur charges. You can finish the lesson using the "
            "recorded classroom scores alone."
        ),
        why=(
            "A test has two distinct jobs here. First capture what the system answered. "
            "Then decide which properties make that answer acceptable. DeepEval packages "
            "the exchange in LLMTestCase and gives a metric the fields it needs. An answer "
            "relevancy judge considers how the reply addresses the question. Supplying "
            "expected_output does not turn that judge into an arithmetic checker. The "
            "question “What is 2+2?” has an unusually strong advantage for testing. We can "
            "verify the result ourselves and isolate the judge’s behaviour."
        ),
        steps=[
            (
                "Freeze the response",
                "Use the second exercise’s requirement to reply with just the number. Save "
                "three possible replies so every reviewer sees identical data. Strip outer "
                "whitespace, then compare the whole remaining string with the required format. "
                "A precise comparison catches extra commentary as well as wrong arithmetic. "
                "Keep the original text so you can explain each failure.",
                """question = "What is 2+2? Reply with just the number."
answers = ["4", "5", "The answer is 4."]
for raw in answers:
    ok = raw.strip() == "4"
    print(repr(raw), ok)""",
                "Only the first reply passes. The second has the wrong value. The third "
                "contains the right value but violates the requested format.",
            ),
            (
                "Test the boundary",
                "Use the 0.90 threshold from the first exercise as the minimum acceptable "
                "score. Substitute fixed scores to "
                "test the decision rule without calling a judge. Include equality and a value "
                "that rounds up on screen. Keep the original precision for the comparison. "
                "Format a second copy for display only after reaching a decision.",
                """minimum = 0.90
for score in [0.89, 0.899, 0.90, 0.91]:
    passed = score >= minimum
    print(score, f"{score:.2f}", passed)""",
                "Expect False, False, True and True. Both 0.899 and 0.90 display as 0.90, "
                "yet only the latter meets the threshold.",
            ),
            (
                "Combine independent checks",
                "Give each frozen reply a hypothetical relevancy score. This set deliberately "
                "awards a high score to an incorrect answer that stays on the subject. Require "
                "both the exact check and the threshold. Print both decisions for every case "
                "so that a reviewer can distinguish a factual error from a judge disagreement.",
                """rows = [("4", 0.96), ("5", 0.98), ("The answer is 4.", 0.92)]
for answer, score in rows:
    exact = answer.strip() == "4"
    relevant = score >= 0.90
    print(answer, exact, relevant, exact and relevant)""",
                "All three pass this simulated relevancy check. Only “4” passes the combined "
                "rule. These numbers illustrate decisions and make no prediction about a live judge.",
            ),
            (
                "Wire a real assertion",
                "For the optional run, save this as test_math_reply.py and run python -m "
                "pytest -q test_math_reply.py in the configured environment. The first "
                "assertion stops a wrong answer before any grading request. The final call "
                "asks DeepEval to measure relevance. Target this file explicitly because the "
                "chapter’s second script requests a live answer at import time.",
                """from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase

def test_reply():
    answer = "4"
    assert answer.strip() == "4"
    case = LLMTestCase(input="What is 2+2?", actual_output=answer)
    metric = AnswerRelevancyMetric(threshold=0.90)
    assert_test(case, [metric])""",
                "Changing answer to “5” must fail the first assertion. With “4”, the final "
                "verdict depends on the configured judge. Record its model, score and reason.",
            ),
        ],
        trouble=[
            ("Collecting tests unexpectedly contacts a provider.",
             "test_02_Groq_Qwen_Vs_GROQ_OpenAI.py computes an answer at module level. "
             "Select only your named test file. Even collection can execute module code."),
            ("A configuration error looks like a quality failure.",
             "A missing model or connection failure gives no valid score. Record it as a "
             "run error, check the configured provider and repeat with the frozen answer."),
            ("Repeating the test changes the score.",
             "Keep answer, rubric, metric version and judge fixed. Record several scores "
             "and inspect their reasons near the threshold before changing your acceptance rule."),
        ],
        challenge=(
            "The second exercise uses an answer relevancy threshold of 0.80. A frozen "
            "reply “4” receives 0.84, 0.79 and 0.87 on three classroom trials. Compare a "
            "rule requiring every trial to pass with a rule using the mean. What would you report?"
        ),
        solution=(
            "Two of three trials pass individually. The mean is 2.50 divided by 3, about "
            "0.833, so a mean-only gate passes. An every-trial gate fails at 0.79. Report "
            "both the exact arithmetic pass and the unstable grading outcome. Set the "
            "aggregation rule before evaluating a release and preserve all three reasons."
        ),
        teacher=(
            "Ask the class which failure they could prove without a model. They can check "
            "the arithmetic and output format directly. Then change the task to explaining "
            "addition to a child. Ask what extra evidence a reviewer would need to judge clarity."
        ),
    ),

    16: dict(
        outcome=(
            "Produce a one-page audit of a recorded DeepEval run. Identify which question "
            "failed, how many cases actually ran, why two retrieval metrics disagree and "
            "which component consumed most of the tokens."
        ),
        setup=(
            "From the repository root, enter chapter_16_DeepEval_Framwork/03_DeepFramework. "
            "Keep this as your working directory for all four independent Python 3.12 blocks. "
            "They read dashboard/snapshot/results.json with the standard library. You can "
            "also follow the printed results on paper. The live dashboard needs its own "
            "services and model configuration. No server, judge or credentials are needed "
            "for this audit."
        ),
        why=(
            "Subsystem A is the ShopSphere chatbot. Subsystem B retrieves passages and "
            "answers questions. Subsystem C evaluates them. The catalogue in metrics_catalog.py "
            "records each metric’s purpose, required fields and threshold. The dashboard and "
            "pytest use the catalogue to stay aligned. A card describes one evaluation, "
            "while a row records a particular case. Read the case count and the reason "
            "before interpreting a colour. The committed snapshot is a sample from a "
            "particular date. It cannot establish how a new model or the entire current "
            "suite would perform."
        ),
        steps=[
            (
                "Identify the sample size",
                "Start with the stored result keyed by answer_relevancy. Inspect the "
                "snapshot’s timestamp before citing any number. Compare the number of "
                "available cases with the number run for this card. Keep the card count "
                "separate from the example count. A dashboard can contain many metrics "
                "while showing only one question for each.",
                """import json
from pathlib import Path

data = json.loads(Path("dashboard/snapshot/results.json").read_bytes())
r = data["results"]["answer_relevancy"]
print(data["captured_at"][:10], len(data["cards"]))
print(r["cases_run"], "of", r["cases_total"])
print(r["score"], r["threshold"], r["status"])""",
                "The September 6, 2026 snapshot contains 25 cards. This card ran 1 of 19 "
                "available cases. The recorded 0.50 misses its 0.70 minimum.",
            ),
            (
                "Read one failed exchange",
                "Inspect the actual response before reading the automated reason. The customer "
                "asked about the refund window. The reply led with processing time after "
                "receipt, then mentioned the return deadline. Mark each sentence against the "
                "question. Check the catalogue fields to see which evidence the metric "
                "received. This explains why an accurate sentence can still hurt relevance.",
                """import json
from pathlib import Path

data = json.loads(Path("dashboard/snapshot/results.json").read_bytes())
row = data["results"]["answer_relevancy"]["rows"][0]
print(row["label"])
print(row["actual_output"])
print(row["reason"])
for card in data["cards"]:
    if card["key"] == "answer_relevancy":
        print(card["needs"])""",
                "The input is “What is your refund window?” The card needs input and "
                "actual_output. Its reason flags the processing-time detail. Lead a revision "
                "with the 30-day return window.",
            ),
            (
                "Explain ranking and recall",
                "Now inspect a separate retrieval question, “How long do refunds take?” "
                "Contextual recall asks whether the retrieved passages cover the reference. "
                "Contextual precision rewards useful passages appearing early. For a "
                "three-passage illustration with useful ranks one and three, precision "
                "at those ranks is 1/1 and 2/3. Average these two values and compare "
                "with the recorded score.",
                """import json
from pathlib import Path

data = json.loads(Path("dashboard/snapshot/results.json").read_bytes())
for key in ["contextual_precision", "contextual_recall"]:
    item = data["results"][key]
    print(key, round(item["score"], 3))
    print(item["rows"][0]["label"])
print(round((1 / 1 + 2 / 3) / 2, 3))""",
                "Expect 0.833 precision and 1.0 recall. The example calculation gives "
                "0.833. An irrelevant second passage can delay useful evidence while all "
                "required facts remain available.",
            ),
            (
                "Account for grading work",
                "Read the run totals for target and judge independently. A metric may "
                "ask several questions to grade one answer. Count calls as well as input "
                "and output tokens. Reconcile the totals, then calculate the judge’s share. "
                "You would need the provider’s rates for each model and token type to turn "
                "this workload into a monetary estimate.",
                """import json
from pathlib import Path

data = json.loads(Path("dashboard/snapshot/results.json").read_bytes())
t = data["tokens"]
a, b = t["target"], t["judge"]
assert a["total"] + b["total"] == t["total"]
print(a["calls"], b["calls"], t["total"])
print(f'Judge share {b["total"] / t["total"]:.1%}')""",
                "Expect 27 target calls, 54 judge calls and 55,761 tokens overall. The "
                "judge used 38,251 tokens, about 68.6% of this sample.",
            ),
        ],
        trouble=[
            ("The issue reproduces on only one dashboard card.",
             "Compare the stored input and actual_output for each card. Separate calls can "
             "generate different replies to the same question. Replay the same frozen reply."),
            ("A high hallucination score looks alarming.",
             "Read scale_hint and the pinned metric version. This catalogue defines 1.00 "
             "as no contradiction with ground truth. Verify the direction before labelling a failure."),
            ("The snapshot file cannot be found.",
             "Print Path.cwd() and confirm the folder ends in 03_DeepFramework. The JSON "
             "path is relative to that folder. Leave the original snapshot unchanged."),
        ],
        challenge=(
            "A second classroom run keeps the same two useful passages but moves them to "
            "ranks one and two. The answer still claims a 60-day window although both the "
            "retrieved policy and the approved policy specify 30. Which measurements should change?"
        ),
        solution=(
            "Average precision becomes (1/1 + 2/2)/2 = 1. Recall stays at 1 if all the "
            "reference facts remain covered. The reply now contradicts both retrieved "
            "and approved evidence. Inspect faithfulness against retrieval_context and "
            "the hallucination check against context. The answer needs correction even "
            "with perfect retrieval. Exact judge scores require an actual evaluation."
        ),
        teacher=(
            "Cover cases_run and show the failed red card. Ask how many of the 19 cases "
            "failed. Reveal that only one ran. A defensible report says one observed "
            "failure and 18 unmeasured cases. Ask what evidence would justify a release decision."
        ),
    ),
    17: dict(
        outcome=(
            "Build a small test-planning exercise for a shopping cart. Choose existing "
            "coverage, call a typed tool, validate a proposed case and decide which work "
            "adds value before giving an agent permission to run a browser."
        ),
        setup=(
            "Work in chapter_17_LangChain/src/chapters with Python 3.12. Step one reads "
            "the bundled JSON. Steps two and three use langchain-core and pydantic v2. "
            "In a fresh virtual environment install them with python -m pip install "
            "langchain-core 'pydantic>=2,<3'. Run each Python example separately. You can "
            "trace the same inputs by hand offline. No model, Jira account or live browser "
            "is required. Step four is a planning prompt."
        ),
        why=(
            "A model call produces a reply. An agent can examine a request, choose a tool, "
            "inspect its result and continue until it can answer. Scripts 001–004 show "
            "model calls, streaming and instructions. Scripts 005–008 introduce independent "
            "requests, tools and structured output. In 009–013 the actions reach a browser "
            "and the planning process uses ticket evidence. Put predictable operations "
            "such as reading an approved test library in Python. Reserve judgment about "
            "coverage gaps for the planner, then validate its proposed actions before "
            "running them."
        ),
        steps=[
            (
                "Inspect the existing library",
                "Start with one simple rule that you can reproduce. Select every row "
                "whose area is cart. Read the titles and actions. This gives a known "
                "baseline before you try similarity search in tta_rag.py. A semantic match "
                "can locate a related test even when its title uses other words, but "
                "similarity alone cannot establish identical coverage.",
                """import json
from pathlib import Path

source = Path("rag_corpus/tta_testcases.json")
cases = json.loads(source.read_bytes())
cart = [c for c in cases if c["area"] == "cart"]
print(len(cases), len(cart))
for case in cart:
    print(case["id"], case["title"])""",
                "Expect 20 cases overall and three cart cases. TTA-010 covers the badge "
                "after adding, TTA-011 covers removal and TTA-012 checks item details.",
            ),
            (
                "Give a tool one clear job",
                "Adapt the tool pattern from 006_Tool.py. The function name, argument type "
                "and docstring tell a caller what it can ask. The dictionary limits this "
                "example to known cases. Invoke the tool directly before involving a model "
                "so a wrong lookup can be debugged independently of any agent decision or model configuration.",
                '''from langchain_core.tools import tool

@tool
def lookup(case_id: str) -> str:
    """Return the cart check for a test ID, or Missing."""
    cases = {"TTA-010": "add badge", "TTA-011": "remove badge"}
    return cases.get(case_id, "Missing")

print(lookup.invoke({"case_id": "TTA-010"}))
print(lookup.invoke({"case_id": "TTA-099"}))''',
                "The tool returns add badge and Missing. A caller should preserve an "
                "unknown ID for review instead of inventing the missing case.",
            ),
            (
                "Validate the proposed link",
                "Script 008 uses a Pydantic response model. Script 013 adds fields for "
                "duplicate, extends and new. Model a small part of that contract here. "
                "The type system checks the permitted labels. Add your own business rule "
                "for an extension. It must point to a test that was actually retrieved in this run.",
                """from typing import Literal
from pydantic import BaseModel

class Link(BaseModel):
    rag_relation: Literal["duplicate", "extends", "new"]
    related_existing_ids: list[str]

hit_ids = {"TTA-010", "TTA-011", "TTA-012"}
link = Link(rag_relation="extends", related_existing_ids=["TTA-010"])
ids = set(link.related_existing_ids)
print(bool(ids) and ids <= hit_ids)""",
                "Expect True. Substitute TTA-099 and the link check becomes False even "
                "though the string is well formed. An invalid relation such as similar "
                "fails model validation.",
            ),
            (
                "Decide what to run",
                "Use the following prompt with a classmate acting as the planner. In the "
                "full example, create_agent receives response_format=TestPlan. The agent "
                "returns the validated plan under structured_response. Review each proposed "
                "case against the supplied actions. Ask which requirement is still "
                "untested and whether the target actually offers the required controls for that case.",
                """Story   The badge must retain its count after a page reload.
Library TTA-010 checks the badge immediately after adding one item.
Actions Add one item, read the badge, reload, read it again.

Draft one test with a title, steps and expected_result.
Choose duplicate, extends or new for rag_relation.
Include related_existing_ids and explain your choice.
Set automatable only if the listed actions are sufficient.""",
                "A sound proposal links TTA-010 as extends, checks a badge of 1 before "
                "and after reload, and identifies persistence as the extra behaviour.",
            ),
        ],
        trouble=[
            ("The planning script still makes calls with --dry-run.",
             "Script 013 stops before browser execution. Ticket fetching and model planning "
             "occur earlier. Use these fixture-based examples for a fully local class."),
            ("The priority fails validation.",
             "Script 008 uses High, Medium and Low. Script 013 expects P0, P1 and P2. "
             "Choose one contract at the boundary and map values explicitly."),
            ("The agent repeats a case under another name.",
             "Compare the precondition, action and expected result against the retrieved "
             "test. Ask for a specific added observation before accepting an extension."),
        ],
        challenge=(
            "An agent proposes three checks. A repeats the immediate add-badge check. "
            "B removes an item and then reloads to confirm the badge stays empty. C asks "
            "to redeem loyalty points, but the given interface offers only cart actions. "
            "Classify the work against the three retrieved cart cases."
        ),
        solution=(
            "A duplicates TTA-010. Reuse it. B extends TTA-011 with an additional persistence "
            "check. C is new relative to this retrieved set, but automatable must be false "
            "for this target. Record the missing control as reason_if_not and ask the "
            "product owner whether loyalty redemption belongs in scope."
        ),
        teacher=(
            "Ask whether add, reload and read can run concurrently like the independent "
            "requests in script 005. They depend on shared cart state and must run in "
            "order. Reading two independent fixture files could run concurrently."
        ),
    ),

    18: dict(
        outcome=(
            "Build retry_lesson.py from four short blocks. Run three test histories through "
            "LangGraph and verify it stops on success or after "
            "three failures. Keep the history for diagnosis."
        ),
        setup=(
            "Use Python 3.12 in a fresh virtual environment. Run python -m pip install "
            "langgraph once. Save all four blocks in order in retry_lesson.py, with a blank "
            "line between them. Run python retry_lesson.py from its folder. Compare your "
            "file with chapter_18_LangGraph/recap/04_Loop_Retry.py. Once the package is "
            "installed the graph runs offline. Without it, draw a table with attempts, "
            "history and next node, then trace the same inputs by hand."
        ),
        why=(
            "A node performs one action and returns changes to shared state. An edge "
            "names what happens next. A conditional edge "
            "runs a routing function after the current node’s updates are applied. The "
            "router in this exercise chooses between trying again and writing a report. "
            "Only a failed attempt can go around the loop, and each trip increases the "
            "attempt count. This gives us a termination argument we can explain before "
            "running any code. The graph needs no language model to make this decision."
        ),
        steps=[
            (
                "Define the state",
                "Create the file and start with the data contract. scripted_outcomes stands "
                "in for an external test runner. attempts counts completed runs, and history "
                "records only outcomes already observed. The report node will write verdict. "
                "Keep the supplied script separate from the observed history so the graph "
                "cannot accidentally report a future result.",
                """from typing import TypedDict
from langgraph.graph import START, END, StateGraph

MAX_ATTEMPTS = 3

class State(TypedDict):
    scripted_outcomes: list[str]
    attempts: int
    history: list[str]
    verdict: str""",
                "Before the first run, attempts is 0 and history is empty. A script must "
                "supply outcomes until the first pass or through all three attempts.",
            ),
            (
                "Write the node and router",
                "Use the current count as a zero-based index. The first call reads element "
                "zero and returns a count of one. With this state definition a returned "
                "history replaces the old list, so append to a fresh copy. The router sees "
                "the updated history. It names the next node without executing it directly.",
                '''def run_test(state: State):
    n = state["attempts"]
    result = state["scripted_outcomes"][n]
    if result not in {"passed", "failed"}: raise ValueError(result)
    return {"attempts": n + 1, "history": state["history"] + [result]}

def should_retry(state: State):
    if state["history"][-1] == "passed":
        return "report"
    if state["attempts"] >= MAX_ATTEMPTS:
        return "report"
    return "run_test"''',
                "A first failure routes to run_test. A first pass routes to report. After "
                "the third failure the count is 3, so the next node must be report.",
            ),
            (
                "Connect the graph",
                "Write the report function, register both nodes and declare the entry "
                "edge. Give each node a short name so the router can refer to it. The report "
                "checks both the last result and the earlier outcomes. When a pass follows "
                "a failure, preserve that evidence in the verdict. This is what distinguishes "
                "a recovery from an immediate pass.",
                """def report(state: State):
    h = state["history"]
    verdict = "failed" if h[-1] == "failed" else "passed"
    if verdict == "passed" and "failed" in h:
        verdict = "recovered"
    return {"verdict": verdict}

g = StateGraph(State)
g.add_node("run_test", run_test)
g.add_node("report", report)
g.add_edge(START, "run_test")""",
                "At this point the entry and both nodes exist. The graph still needs "
                "the decision and exit edges in the next block before it can run.",
            ),
            (
                "Compile and prove the routes",
                "Add both permitted destinations to the conditional edge. Connect report "
                "to END and compile the definition into an executable graph. For each script, "
                "pass fresh state into invoke. Check the observed history and verdict. The "
                "first script includes an unused failure. If it appears in history, the "
                "graph continued after a pass.",
                """g.add_conditional_edges("run_test", should_retry, ["report", "run_test"])
g.add_edge("report", END)
app = g.compile()
p, f = "passed", "failed"
cases = [([p, f], [p], p), ([f, f, p], [f, f, p], "recovered"),
         ([f, f, f], [f, f, f], f)]
for script, seen, expected in cases:
    out = app.invoke({"scripted_outcomes": script, "attempts": 0,
                      "history": [], "verdict": ""})
    assert (out["history"], out["verdict"]) == (seen, expected)
    print(out["attempts"], out["verdict"])""",
                "The three lines are 1 passed, 3 recovered and 3 failed. A recovery "
                "suggests an intermittent problem. It cannot tell you the root cause.",
            ),
        ],
        trouble=[
            ("An IndexError appears after two failures.",
             "The script ended before a pass or the retry cap. Supply a third outcome "
             "or introduce a separate incomplete-data verdict rather than inventing a result."),
            ("A recovery is reported as a clean pass.",
             "Returning only [result] replaces prior history in this schema. Return "
             "state['history'] + [result] and inspect the two-failure example again."),
            ("The graph keeps retrying.",
             "Trace attempts after every node. Return the incremented count, use >= for "
             "the cap and avoid adding a second unconditional edge back to run_test."),
        ],
        challenge=(
            "The final finder compares two saved builds. A test called test_products_load "
            "passes in build one and fails in build two. Design a human review step before "
            "quarantining it. What state must survive the pause, and what happens if the "
            "reviewer declines?"
        ),
        solution=(
            "Preserve the test ID, both build IDs and their statuses. Follow "
            "05_Memeory_Checkpoint.py and 06_Human_In_Loop.py to compile with a checkpointer "
            "and a distinct thread_id. Pause with interrupt in a review node and resume "
            "with Command(resume=answer) on the same thread. Route approval to quarantine "
            "and refusal to skip, then report the decision. An in-memory saver only lasts "
            "for the current process. Keep any external action after approval."
        ),
        teacher=(
            "Cover the router and ask where the second failure should go. With two "
            "completed attempts, one retry remains. Ask whether replacing that node with "
            "a model would improve this rule. The counter already gives a testable decision. "
            "A model is more useful for proposing causes from logs, as in the final project."
        ),
    ),
    19: dict(
        outcome=(
            "Create a small acceptance suite for Job Tracker AI. Verify that a card "
            "survives a move and reload, a search leaves stored data intact, and an "
            "export restores the intended jobs. Produce a short evidence report for the team."
        ),
        setup=(
            "Use only fictional records. In a disposable copy of Project_Job_TRACKERAI "
            "with Node.js 22.12 or later and npm available, run npm ci and then npm run dev. Open the "
            "address printed by Vite in a fresh browser profile. Use a second empty test "
            "profile for restore checks. Confirming an import replaces the current board. "
            "For a paper lab, trace the examples against src/App.jsx, src/constants.js "
            "and src/db.js. No job service, personal résumé or AI key is needed."
        ),
        why=(
            "The app stores jobs in an IndexedDB database called job-tracker-ai. The "
            "jobs store uses id as its key. A move updates the existing record and a "
            "reload reads stored records back into React. The displayed cards are a "
            "filtered view, so an invisible card could be hidden by search, assigned to "
            "another column or genuinely missing. Test those explanations separately. "
            "A backup gives you a second representation of the data. Compare stable "
            "identifiers and business fields across the screen, the JSON and a clean "
            "restore instead of relying on card order."
        ),
        steps=[
            (
                "Seed a disposable board",
                "Save this JSON as jobs-demo.json. On an empty practice board choose "
                "Import JSON, select the file and read the confirmation count before "
                "accepting. The file uses two distinct IDs with the same company so a "
                "mistake that treats company as the unique identifier becomes visible. "
                "The third record gives search a useful contrast.",
                """{
  "version": 1,
  "jobs": [
    {"id":"j1","company":"Demo Labs","role":"QA","status":"wishlist"},
    {"id":"j2","company":"Demo Labs","role":"SDET","status":"applied"},
    {"id":"j3","company":"Orbit","role":"QA","status":"interview"}
  ]
}""",
                "The confirmation must show three jobs. Expect one card each in Wishlist, "
                "Applied and Interview. The two Demo Labs roles should remain distinct.",
            ),
            (
                "Move one card and reload",
                "Drag Demo Labs QA from Wishlist into Applied. Wait for the board to "
                "reflect the move, then reload at exactly the same address. Compare the "
                "company and role together to avoid mistaking the existing SDET card for "
                "the moved job. A successful move preserves the total and changes only "
                "one job’s status.",
                """Checkpoint       Wishlist   Applied   Interview   Total
After import         1          1          1          3
After move           0          2          1          3
After reload         0          2          1          3

Applied should contain Demo Labs / QA and Demo Labs / SDET.
Interview should still contain Orbit / QA.""",
                "Expect the same three cards after reload. If QA appears twice, check "
                "whether two records were created or the same card was rendered twice.",
            ),
            (
                "Separate search from storage",
                "Enter each query and count visible cards across the board. App.jsx trims "
                "the query, lowercases it and searches company or role using substring "
                "matching. Compare a shared company with a shared role. Keep the final "
                "search active and choose Export JSON. The export should include all jobs "
                "even when none are visible.",
                """Query typed       Expected visible records after the move
"  dEMo  "        j1, j2
"QA"              j1, j3
"det"             j2
"missing"         none

Export JSON while the query is missing.
Clear the search and recount the cards.""",
                "Expect counts of 2, 2, 1 and 0, then three after clearing. The export "
                "should still contain three records because exportJobs uses the full jobs array.",
            ),
            (
                "Check a clean restore",
                "Open the downloaded JSON as text and compare the IDs and statuses below. "
                "In the second empty test profile, select that backup and cancel once. "
                "Confirm nothing changed. Repeat and accept only after verifying this is "
                "the disposable board. Reload and compare the same three IDs in a fresh "
                "export. Generated timestamps can legitimately differ.",
                """Expected backup fields
version       1
jobs.length   3

id   company      role   status
j1   Demo Labs    QA     applied
j2   Demo Labs    SDET   applied
j3   Orbit        QA     interview

Unique IDs    3""",
                "Cancellation leaves the second board empty. After confirmation and reload, "
                "the second board has two Applied cards and one Interview card. All three "
                "expected IDs survive the round trip.",
            ),
        ],
        trouble=[
            ("A reload opens an empty board.",
             "Compare the browser profile, scheme, hostname and port. A different Vite "
             "port or switching between localhost and 127.0.0.1 changes the storage origin."),
            ("The import count is smaller than the file.",
             "normalizeImportedJobs discards rows whose company or role is blank after "
             "trimming. Cancel the import and inspect the rejected records before proceeding."),
            ("A backup seems different on every export.",
             "Compare a projection of id, company, role and status sorted by id. The "
             "exportedAt timestamp changes, and array ordering is incidental to this check."),
        ],
        challenge=(
            "On paper, add two rows to the original three-job file. j4 has company "
            "“North”, role “QA” and status “pending”. j5 has company “West”, a role "
            "containing just spaces and status “offer”. Predict the confirmation count "
            "and column counts. Would you accept this import experience for real users?"
        ),
        solution=(
            "The application trims the blank role and excludes j5. The unknown status "
            "on j4 falls back to wishlist. The confirmation count is four. The original "
            "fixture therefore gives two Wishlist, one Applied and one Interview. File "
            "a usability suggestion to preview skipped rows and changed statuses before "
            "replacement. This behaviour follows the current implementation, so compare "
            "it with agreed import requirements before calling it a defect."
        ),
        teacher=(
            "Hide the cards with a search and ask the class whether the data was deleted. "
            "Ask for two independent observations. Clearing the query restores all cards, "
            "and the exported JSON still contains all three IDs. Then ask which test "
            "demonstrates persistence. That requires a reload or a clean restore."
        ),
    ),
}
