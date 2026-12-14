"""Offline teaching material. For each check the first option is correct.
The builder rotates the choices before publishing. Paths are relative to each chapter.
"""

lessons = []


def lesson(title, goal, intro, steps, label, example, question, choices, why, practice, links):
    lessons.append(dict(title=title, goal=goal, intro=intro, steps=steps, label=label,
                        example=example, question=question, choices=choices, why=why,
                        practice=practice, links=links))


lesson(
    "LLM basics", "How a model reads a prompt",
    "A large language model (LLM) uses preceding text to predict the next token. Ask for a “test” and it could describe a school exam. Add “checkout” and “empty cart” to give the model a specific job.",
    [
        ("split", "Tokens", "Split the text", "A token may be a whole word, part of a word or punctuation. The words here are a classroom simplification."),
        ("join", "Attention", "Use context", "When predicting what follows “test checkout”, a causal model can use both words. The toy heatmap lets every position see the whole sentence."),
        ("ai", "Prediction", "Choose a token", "The model scores possible next tokens. After one is chosen, the model repeats the process with the longer text."),
    ],
    "Two versions of one request",
    "A   Write a test.\n\nB   Write one checkout test for an empty cart.\n    Give the action and expected result.\n    Label anything the requirements do not specify.",
    "The model says an empty cart shows a red banner. What would establish that as the expected result?",
    ["A product rule describing the banner", "Two identical model answers", "A high attention weight for “cart”"],
    "The prompt narrows the task. Only a requirement or an agreed product decision can establish the expected behaviour.",
    "In the attention demo, compare “test the cart” with “test the empty cart”. Follow one row of the heatmap. Treat the weights as an illustration, then write down one rule you still need from the product owner.",
    {"Attention demo": "attention_interactive.html", "Transformer walkthrough": "attention_is_all_you_need.html", "Recap": "Notes.md"},
)

lesson(
    "Prompt engineering", "From a requirement to a test case",
    "A useful prompt tells the model which source to trust, what to produce and what to do when evidence runs out. Use the RICE-POT template to give the reader a way to check each row.",
    [
        ("note", "Brief", "Name the job", "Role and Instructions define the job. Ask a QA analyst for a test case with one observable result."),
        ("file", "Evidence", "Set limits", "Context, Example and Parameters supply the requirement, a model row and a rule for missing details."),
        ("check", "Review", "Trace each row", "Output and Tone specify the columns and writing style. Compare each expected result with its source before accepting it."),
    ],
    "Copyable RICE-POT prompt",
    "Role: QA analyst\nInstructions: Draft one positive API test.\nContext: POST /booking returns a bookingid for a valid booking.\nExample: TC-01 | action | expected result | evidence\nParameters: Flag unknowns. Use only the context.\nOutput: One row with the four given columns.\nTone: Concise and factual.",
    "Which detail can this prompt support without further documentation?",
    ["The response contains a bookingid", "The endpoint always returns HTTP 201", "The response arrives within 200 ms"],
    "The description supplies one response field. The status and time budget still need evidence. A plausible default can turn into a false failure.",
    "Compare a Restful Booker case with the API PDF. Then inspect the generated CSV. Its rows describe VWO login, so keep the datasets separate. For the Selenium project, trace one login action from a page object to an assertion.",
    {"RICE-POT": "Project1_TC_Gen/RICE_POT_FRAMEWORK/RICE_POT.md", "Booking API": "Project1_TC_Gen/Restful-booker.pdf", "Booking cases": "Project1_TC_Gen/Restful_Booker_API_Test_Cases.md", "Login CSV": "Project1_TC_Gen/output/deepseek_csv_20260524_0d9b7c.csv", "Selenium project": "Project2_Selenium_Framework/Problem.md", "Evidence rules": "Anti_Hallucinations_Rules.md", "Template library": "templates/"},
)

lesson(
    "Jira test plans", "Turn one ticket into a reviewable plan",
    "B.L.A.S.T. stands for Blueprint, Link, Architect, Stylize and Trigger. In this project a React screen requests a Jira issue, an Express service fetches the facts and a model proposes the contents of a test plan.",
    [
        ("file", "Ticket", "Read the issue", "Define the goal and confirm the connection. Collect the summary, description and acceptance criteria for one ticket."),
        ("ai", "Draft", "Separate facts", "Ask for structured JSON. Give every field a meaning, including an explicit value for missing dates and owners."),
        ("note", "Plan", "Render sections", "A fixed renderer turns normalized fields into a Markdown plan with 13 sections. Review scope, risks and exit criteria."),
    ],
    "Classroom ticket and plan excerpt",
    "Ticket   Show the discounted cart total.\nRule     The displayed total must equal the API total.\n\nScope    Compare the cart and API after a discount.\nExit     All agreed cart examples match the API.\nOwner    TBD\nDate     TBD",
    "The team has supplied no release date. What should appear in the schedule?",
    ["TBD until the team confirms it", "The day the plan was generated", "The end of the current sprint"],
    "A planning date changes commitments. The chapter’s template keeps missing information visible so a reviewer can resolve it.",
    "On paper, add an entry criterion and one risk to the draft. Compare both with the template. For a live demo use a training Jira project, follow the setup guide and review the rendered plan alongside the source ticket.",
    {"App setup": "README.md", "B.L.A.S.T.": "B.L.A.S.T.md", "Jira fetch": "architecture/jira-fetch.md", "Generation": "architecture/groq-generate.md", "Plan template": "architecture/test-plan-template.md"},
)

lesson(
    "n8n workflows", "Follow one item through an automation",
    "In n8n a trigger starts a workflow. Each connected node receives items, does a job and hands the result to the next node. The PRD exercise turns product requirements into rows for a spreadsheet.",
    [
        ("play", "Trigger", "Read one item", "Start with one sample requirement or a single row of the batch CSV. Keep the ticket key on the item."),
        ("ai", "Agent", "Draft cases", "The model proposes test steps and expected results. Turn the response into individual items and check required fields."),
        ("file", "Output", "Inspect rows", "Preview the output before enabling a spreadsheet write. A ticket with two proposed cases should yield two identifiable rows."),
    ],
    "Dry run with a fictional ticket",
    "Input     CART-7 · Show the discounted total\nCase 1    CART-7 | Apply coupon | Total decreases\nCase 2    CART-7 | Remove coupon | Original total returns\n\nBefore writing, confirm both requirements with the owner.",
    "Two cases appear in one spreadsheet cell. Which handoff would you inspect first?",
    ["The items arriving at the sheet node", "The worksheet colour", "The time of the trigger"],
    "Look at the number and shape of incoming items. One item containing the whole model response needs to be split before a row can represent a single case.",
    "Inspect the QA Buddy chat trigger, then compare the Jira and batch flows. Keep write and scheduling nodes disconnected for a dry run. Try the same input-and-review pattern with ContentForge, the social workflow and the résumé template.",
    {"Workflow guide": "README.md", "QA Buddy": "n8n_AIAgent/AI_3X_01_QA_Buddy.json", "Jira agent": "n8n_AIAgent/AI_3X_02_JIRA_Agent.json", "PRD to sheet": "n8n_AIAgent/AI_3X_03_Read_PRD_TestCases_Excel.json", "CSV batch": "n8n_AIAgent/AI_3X_04_Read_PRD_TestCases_Excel_v2.json", "Social agent": "n8n_AIAgent/AI_3X_05_Social_media_AI agent.json", "ContentForge": "social_ai_agent/contentforge/README.md", "Content guide": "skillfile_content_generation/SKILL.md", "Résumé guide": "resume-tailor/SKILL.md"},
)

lesson(
    "LangFlow agents", "Compare two test reports visually",
    "LangFlow lets you wire inputs, models and outputs on a canvas. In the flaky test analyzer, the useful evidence is a pair of Playwright results for each test. Match tests by name before comparing their outcomes.",
    [
        ("file", "Inputs", "Load reports", "Choose two builds with the same test suite. Check the code revision and environment before interpreting a change."),
        ("join", "Compare", "Pair the tests", "Put both statuses on one row for each test. A test missing from a report needs its own label."),
        ("search", "Review", "Pick a follow-up", "Opposite results suggest a candidate for investigation. Repeated failures deserve a reproducible bug report and evidence."),
    ],
    "Sample reports · Keep each attempt",
    "Test           Build A     Build B\nAdd item       passed      passed\nCoupon         passed      failed → passed\nPayment        passed      failed → failed\nGuest          passed      skipped",
    "Which test recovered on retry in Build B?",
    ["Coupon", "Payment", "Guest"],
    "The coupon check timed out and passed on retry. Preserve both attempts. Payment failed twice and the guest case never ran in B.",
    "Sketch two file inputs and one output. Trace a single test through the analyzer prompt. For the API contract exercise, compare a numeric field with the required string type. Check the schema directly before accepting the model’s diagnosis.",
    {"First flow": "Project/AI3X_001_HelloWorld.json", "Analyzer": "Project/AI3X_002_Flaky_Test_AIAgent.json", "Sample reports": "flaky_test_analyzer_ai_Agent/ui/samples/", "Analyzer prompts": "flaky_test_analyzer_ai_Agent/PROMPTS.md", "React UI": "flaky_test_analyzer_ai_Agent/ui/README.md", "Bug triage": "Project/AI3X_003_Bug_Triage_AI_Agent.json", "Contract validator": "Project/AI3X_004_API_Contract_Validator.md", "Compare tools": "LangFlow vs LangGraph vs LangSmith.md"},
)

lesson(
    "Content creation", "Teach one finding in several formats",
    "A test report already contains the material for a useful lesson. Start with one observation, explain what you inspected and offer a small action students can try. The course calls this Hook, Story, Offer.",
    [
        ("bulb", "Hook", "Ask a question", "Start with a concrete puzzle. How did the same coupon test time out and still finish green in one build?"),
        ("search", "Story", "Show evidence", "Place the two report rows side by side. Name the uncertainty and the next check you would perform."),
        ("gift", "Offer", "Give a next step", "Invite the reader to try the comparison on their own last two runs. A carousel can show each row on a separate slide."),
    ],
    "A short post from Chapter 05",
    "Our coupon check went red, then green. Was it flaky?\n\nIn Build B the banner timed out, then the coupon check passed.\nPayment failed twice. Next I’ll compare the two coupon traces.\n\nTry pairing one test from your last two runs. What changed?",
    "Which headline preserves the evidence?",
    ["One coupon test recovered on retry", "A flaky test caused all our failures", "We cut failures by 80%"],
    "The reports show a recovery. A cause or percentage improvement would require more evidence.",
    "Write the hook as a video opening. Sketch the story in three frames, expand it to a 7–9 slide carousel and write a short post. Read them side by side and circle any claim that gained a number or a cause during rewriting.",
    {"Planning sheet": "00_Hook_Story_Offer_Planning.md", "YouTube": "01_YouTube_Video_Template.md", "Reel": "02_Instagram_Reel_Template.md", "Instagram": "03_Instagram_Post_Template.md", "Carousel": "04_Instagram_Carousel_Template.md", "Medium": "05_Medium_Article_Template.md", "Blog": "06_Blog_Post_Template.md", "LinkedIn": "07_LinkedIn_Post_Template.md"},
)


lesson(
    "RAG", "Answer from the right passage",
    "Retrieval-augmented generation (RAG) looks up relevant text before asking a model to answer. A good test separates two questions. Did retrieval find the right passage? Did the answer use it correctly?",
    [
        ("split", "Index", "Make chunks", "Split a document into passages that keep rules and exceptions together. An embedding turns each passage into numbers used to compare meaning."),
        ("search", "Retrieve", "Rank candidates", "Find passages similar to the question. Hybrid search also uses exact terms. A reranker can reorder this short list before generation."),
        ("note", "Answer", "Check the claim", "Read the answer against its cited passage. If none of the passages contains the rule, ask for the right source."),
    ],
    "Retrieval exercise with the ShopSphere policy",
    "Question   Who pays return shipping for a defective item?\n\nA   Most items can be returned within 30 days of delivery.\nB   ShopSphere pays return shipping for defective or wrong items.\nC   The buyer pays for a change of mind.",
    "Which passage directly supports the answer?",
    ["B", "A", "C"],
    "B names the payer and the reason. A has the right topic but answers a different question. C applies to a different reason for returning the item.",
    "Start with the basic explorer. Record the top passages for one question before reading its answer. Compare the n8n and LangFlow flows, then the hybrid example. Repeat with an exact ticket key and compare the rankings.",
    {"Basic explorer": "Basic_RAG/rag-explorer/README.md", "n8n RAG": "n8n_BASIC_RAG/AI3X_Basic_RAG.json", "LangFlow RAG": "LangFlow_RAG/AI_3X_Naive RAG.json", "Chunking": "LangFlow_RAG/AI_3X_Naive RAG_Imporve_Chunk.json", "Advanced guide": "Advance_RAG/Advanced_RAG_Explained.html", "Retrieval code": "Advance_RAG/rag_core.py"},
)

lesson(
    "QABuddy.ai", "Find evidence across a QA team",
    "A meeting transcript, a test case and a build log have different shapes. QABuddy indexes each source in suitable pieces, then combines keyword matches with similarity in meaning so an answer can cite the original evidence.",
    [
        ("file", "Sources", "Preserve details", "Keep each meeting timestamp, ticket key or code location attached to its text. A useful citation takes you back to the claim."),
        ("join", "Search", "Combine ranks", "Exact search catches VWO-2002. Similarity can find a discussion of a slow coupon banner. Reciprocal rank fusion combines both ordered lists."),
        ("check", "Citations", "Verify the answer", "Rerank the candidates. For an action item, check the speaker and timestamp. If the evidence is missing, say what is unknown."),
    ],
    "Sprint 42 planning notes · shortened",
    "00:02  applyCouponTest is intermittent. Ticket VWO-2002.\n00:05  Priya will replace fixed sleeps with explicit waits.\n00:09  Rahul takes ownership of VWO-2002.\n00:21  Priya fixes the waits. Rahul updates the traceability matrix.",
    "Who is assigned the code change to replace fixed sleeps?",
    ["Priya", "Rahul", "The transcript never says"],
    "The 00:05 statement and 00:21 action list name Priya. Ticket ownership and implementation can belong to different people.",
    "Write a cited answer with a timestamp. Ask a second question about the delivery date. Check whether the source gives one. Compare this retrieval check with the project’s evaluation script and its expected sources.",
    {"Project setup": "README.md", "Ten sources": "data/README.md", "Sprint 42": "data/07_meeting_notes/sample_sprint42_planning.md", "Architecture": "docs/architecture.md", "Evaluation": "scripts/eval.py", "Deployment": "docs/deploy-droplet.md"},
)

lesson(
    "MCP basics", "How an assistant reaches a tool",
    "The Model Context Protocol (MCP) gives an application a common way to connect to servers that offer tools, resources and prompts. The host runs the assistant. A client inside it communicates with a server.",
    [
        ("browser", "Host", "Start a request", "A user asks the host for a case. The host manages the conversation, connections and user permissions."),
        ("edge", "Client", "Send a message", "The client sends a structured request. JSON-RPC uses an identifier so a reply can be matched to its request."),
        ("tool", "Server", "Return data", "A tool performs a named operation. A resource supplies content at a URI. A saved prompt gives the user a reusable template."),
    ],
    "Three operations on one test library",
    "Tool       search_test_cases(query=\"checkout\")\nResource   testcases://modules\nPrompt     review_test_case",
    "An app wants to read the list of module names at a known URI. Which primitive fits?",
    ["Resource", "Prompt", "Tool"],
    "The server exposes the content by address. A search with computed parameters would suit a tool, while a reusable review template would suit a prompt.",
    "Draw the host, client and server. Add a request ID and match it to the reply. Compare a local process using standard input and output with a remote HTTP connection. Mark where the host should request user approval for a side effect.",
    {"MCP tutorial": "MCP.md"},
)

lesson(
    "Build an MCP server", "Expose a test library with FastMCP",
    "The test-case server reads a 5,000-row CSV at startup. A client can request one test or a short filtered list. Reuse the same data behind a tool, a resource and a user-selected prompt.",
    [
        ("file", "CSV", "Read once", "Load the rows and identify the test ID, module and steps. Decide how a missing ID should be reported."),
        ("tool", "FastMCP", "Choose an operation", "The server registers Python functions with tool, resource and prompt decorators. Input types and documentation describe what the caller can supply."),
        ("search", "Inspector", "Verify one result", "Request VWO-1001. Inspect the Steps array. Then compare the count for a filtered query with its requested limit."),
    ],
    "Inspector checklist · example arguments",
    "get_test_case(test_id=\"VWO-1001\")\nsearch_test_cases(query=\"invite user\",\n                  module=\"user management\", limit=3)\ntest_case_stats(group_by=\"status\")\n\nRead the resource testcases://modules",
    "A user asks for at most three matching cases. Which operation accepts this limit?",
    ["search_test_cases", "get_test_case", "test_case_stats"],
    "The search tool takes a query and limit. The other calls look up one ID or aggregate the dataset.",
    "Follow the project setup, then use the Inspector to try each call. Check that the four status totals sum to 5,000. In a stdio server, send diagnostic logs to stderr so they stay separate from protocol messages.",
    {"Inspector instructions": "testcase-creator-mcp/README.md", "Server code": "testcase-creator-mcp/server.py", "Build prompt": "Prompt.md"},
)

lesson(
    "Python for testers", "Turn raw results into a check",
    "Start with values and names. Use functions to express rules, collections to hold examples and pytest to report whether an expectation holds. The embedded Python book walks through all 21 exercise folders.",
    [
        ("file", "List", "Read the data", "The five strings below record outcomes in order. A list can contain the same value more than once."),
        ("search", "Filter", "Keep matches", "filter tests each item with the supplied function. list collects the matching items so you can print or count them."),
        ("check", "Assertion", "State a rule", "Add an assertion that the number of passing results is two. Change a status and observe which expectation breaks."),
    ],
    "Exercise 16 · 107_Lab.py",
    'test_results = ["PASS", "FAIL", "PASS", "SKIP", "FAIL"]\n\npass_give = list(filter(lambda x: x == "PASS", test_results))\nprint(pass_give)',
    "What does this program print?",
    ["['PASS', 'PASS']", "['PASS']", "2"],
    "The filter keeps both matches in their original order. Use len(pass_give) if you need the count.",
    "In the Python book, compare the original and classroom examples. Trace a list through a function and a dictionary, then try the final pytest exercise. The original test_method2 expects 1 − 1 to equal 2, so its failure is useful evidence.",
    {"Filter lab": "ex_16_MAP_Filters/107_Lab.py", "First tests": "ex_21_PyTest/test_180.py", "Failing assertion": "ex_21_PyTest/test_181.py"},
)

lesson(
    "CrewAI agents", "Give a QA analyst one clear task",
    "CrewAI separates the agent’s role from the work it receives. An agent describes who works on a problem, a task describes what to produce and a crew coordinates the run.",
    [
        ("ai", "Agent", "Set the role", "Give a senior QA analyst a goal, relevant background and a configured model. Use training requirements that are safe to share."),
        ("note", "Task", "Specify the output", "Request a numbered list of 5–10 cases for a login form. Include the Remember Me control in the scope."),
        ("play", "Crew", "Review the run", "Add the analyst and task to a Crew. kickoff() starts the work. Check the output for missing requirements and duplicate cases."),
    ],
    "Python excerpt · after agent and task setup",
    "crew = Crew(\n    agents=[qa_agent],\n    tasks=[test_case_task],\n    verbose=True\n)\nresult = crew.kickoff()\nprint(result)",
    "Where should you specify that the result must be a numbered list?",
    ["The task’s expected_output", "The agent’s backstory", "The crew’s verbose setting"],
    "The task defines the deliverable. A biography describes the agent and verbose controls logging. Neither specifies the required output format.",
    "Sketch one positive and one negative login case. Compare them with the analyst task. For the triage project, separate the impact of a bug from the order in which it should be fixed. Pass both decisions to the next reviewer.",
    {"Test analyst": "01_test_analyst_Agent.py", "Research and writing": "02_Research_Write_AI_Agent.py", "Bug triage": "03_Build_QABugTriageCrew.py", "Triage revision": "04_Build_QABugTriageCrew_Prod.py", "QA pipeline": "05_QAPipeline_TP_TC_TW_PW.py", "Final plan": "Final_QA_Pipeline.md"},
)


lesson(
    "Jira QA pipeline", "Track each requirement to a test",
    "This Streamlit project divides the job across four agents. An analyst extracts requirements, a planner sets scope, a case writer designs tests and a Playwright writer creates automation. Python checks the handoff between stages.",
    [
        ("file", "Requirement", "Quote the ticket", "VWO-48 reports a zero cart total after SAVE20. Preserve the original rule and give it an ID. Separate explicit details from assumptions."),
        ("pencil", "Plan & cases", "Choose boundaries", "The defect starts with three items. Test two and three items and connect each case to the requirement it checks."),
        ("browser", "Automation", "Compute coverage", "Validate the generated objects and their references. Build a matrix from those references and report missing links for review."),
    ],
    "Worked example from the VWO-48 fixture",
    "R1   SAVE20 reduces the subtotal by 20% for 3+ items.\nR2   The cart total matches the API discountedTotal.\n\nTC1  Four items. API returns 72.00. UI shows 0.00.\n     Check UI total == API total.     Links to R2.",
    "Which rule still needs an independent check after TC1?",
    ["R1, the calculation of the discount", "R2, equality of the API and UI totals", "Neither, both are proven by TC1"],
    "TC1 directly compares the two totals and exposes a mismatch. To check R1, start with a known subtotal such as 90.00 and independently calculate 90 × 0.80 = 72.00.",
    "Add a second case for R1. Remove its ID link and recompute your matrix by hand. Compare with the traceability code. In the app, inspect how the Jira gateway selects MCP or REST and where the pipeline validates each agent’s output.",
    {"App tutorial": "README.md", "Source ticket": "fixtures/VWO-48.json", "Gateway": "src/jira_qa_crew/jira/gateway.py", "Validation": "src/jira_qa_crew/services/validation.py", "Traceability": "src/jira_qa_crew/services/traceability.py", "Playwright check": "tools/playwright-check/README.md"},
)

lesson(
    "LLM evaluation", "Grade the answer and the evidence",
    "Two good answers can use different words. Build a small golden dataset of questions, reviewed answers and source passages. Score the property you care about and keep exact assertions for fields that must match.",
    [
        ("note", "Reference", "Write a rubric", "Specify the important facts and allowed variations. For return windows the number and the starting event both matter."),
        ("ai", "Answer", "Capture evidence", "Save the generated response beside the passages the model received. Record the model, time and cost for comparison."),
        ("search", "Evaluation", "Score separately", "Relevance asks whether the reply addresses the question. Faithfulness asks whether the supplied passages support its claims."),
    ],
    "Two replies to “How long do I have to return a standard item?”",
    "Policy   Most items can be returned within 30 days of delivery.\nReply A  You have 30 days from delivery.\nReply B  You have 60 days from delivery.",
    "How should you describe reply B?",
    ["It addresses the question but contradicts the passage", "It is accurate because it mentions delivery", "It is off topic because it uses different words"],
    "The reply is about the correct subject. Its 60-day window conflicts with the source. A relevance score alone could overlook this defect.",
    "Add a third reply that paraphrases A. Grade each reply by hand before consulting an automated judge. Compare disagreements, repeat the run and document any decision that changes.",
    {"Evaluation notes": "README.md"},
)

lesson(
    "DeepEval", "Turn a score into a test result",
    "A DeepEval test case records the question and the system’s answer. A metric evaluates one quality and a threshold sets the pass condition. The chapter’s first exercise uses an answer relevancy threshold of 0.9.",
    [
        ("file", "Test case", "Record the answer", "Pair the input with actual_output. Additional fields such as a reference or context are useful only when the selected metric reads them."),
        ("ai", "Judge", "Score relevance", "The judge estimates how well the output addresses the question. It can produce a score and an explanation."),
        ("check", "Threshold", "Decide the result", "For this metric, scores at or above 0.90 pass. Use the slider below to vary the score without calling a model."),
    ],
    "Python · adapted from the first DeepEval test",
    'from deepeval import assert_test\nfrom deepeval.metrics import AnswerRelevancyMetric\nfrom deepeval.test_case import LLMTestCase\n\ncase = LLMTestCase(input="What is 2+2?", actual_output="4")\nassert_test(case, [AnswerRelevancyMetric(threshold=0.9)])',
    "If the judge gives a relevance score of 0.89, what happens?",
    ["The scored assertion fails", "It passes after rounding to one decimal", "The expected answer automatically overrides the score"],
    "The selected threshold is 0.90 and 0.89 falls below it. For this arithmetic question, also check the actual numeric answer directly.",
    "Move the score to 0.89, 0.90 and 0.91. Predict the boundary result each time. For the real pytest exercise, use a separate Python environment and a configured judge. Live model calls can cost money.",
    {"Setup notes": "Notes.md", "First test": "test_01_Anwser_Relevancy.py", "Two models": "test_02_Groq_Qwen_Vs_GROQ_OpenAI.py"},
)

lesson(
    "DeepEval framework", "Trace a bad score back to its cause",
    "The framework grades two systems, a ShopSphere chatbot and a RAG explorer. A separate judge evaluates their answers. The dashboard and pytest read a shared metric catalogue so the same rules apply in both places.",
    [
        ("browser", "Target", "Capture the run", "Send one question to the target. Keep the answer, retrieved passages and model details together."),
        ("search", "Judge", "Inspect the inputs", "Check whether a metric compares the answer with retrieved text or with a trusted reference. A stale passage can be repeated faithfully."),
        ("note", "Report", "Read the reason", "Review individual cases, reasons and thresholds. Track the judge’s token use separately from the system under test."),
    ],
    "Classroom example · stale retrieval",
    "Trusted policy     30 days from delivery\nRetrieved passage  60 days from delivery (outdated)\nAnswer             You have 60 days from delivery.",
    "Which issue would you investigate first?",
    ["The version of the indexed policy", "The spelling of “delivery”", "The colour of the dashboard card"],
    "The answer agrees with its passage. The passage disagrees with the current policy. Fix the source or retrieval process and run the same case again.",
    "Find the return window in the policy file. Compare one RAG golden case with its metric definition and the recorded dashboard output. For safety or conversation metrics, read their individual grading criteria before interpreting a high score.",
    {"Chatbot": "01_Chatbot_Shopeasy_chatbot/01_chatbot/README.md", "RAG explorer": "02_RAG_Explorer/02_rag_explorer/README.md", "Return policy": "02_RAG_Explorer/02_rag_explorer/data/ecommerce/return_policy.md", "Framework": "03_DeepFramework/README.md", "Metrics": "03_DeepFramework/metrics_catalog.py", "RAG cases": "03_DeepFramework/datasets/rag_goldens.py", "Illustrated guide": "How_The_DeepEval_Framework_Works.html"},
)

lesson(
    "LangChain agents", "Get test cases in a predictable shape",
    "An agent can decide when to call a tool and how to use the result. The LangChain lessons move from a single model call to typed test cases, browser actions and a Jira workflow with a local test library.",
    [
        ("note", "Story", "Describe the goal", "A signed-in shopper wants to add items to a cart. Request two test cases with explicit actions and expected results."),
        ("tool", "Agent", "Choose capabilities", "Supply the model, instructions and any required tools. In example 008, a Pydantic schema describes the final response."),
        ("file", "Typed cases", "Validate the result", "Read the structured_response field. The schema checks the shape. A reviewer must still verify that each expected result follows the story."),
    ],
    "Python · TestCase fields from script 008",
    'from typing import Literal\nfrom pydantic import BaseModel\n\nclass TestCase(BaseModel):\n    title: str\n    description: str\n    steps: list[str]\n    expected_result: str\n    priority: Literal["High", "Medium", "Low"]\n    tags: list[str]',
    "Which value satisfies this priority field?",
    ["High", "P0", "Urgent"],
    "Literal restricts the field to the three exact strings. A valid priority still says nothing about whether the proposed steps can reproduce the scenario.",
    "Read scripts 001–004 for model setup, 005–007 for parallel work and tools, and 008 for typed answers. Then trace how 009–013 add Playwright, Jira, local retrieval and a simulated Slack report. Use training data when following the live examples.",
    {"All scripts": "src/chapters/", "Chapter notes": "LangChain_Notes.html", "Typed output": "src/chapters/008_Structure_output.py", "Browser tools": "src/chapters/playwright_tools.py", "Local retrieval": "src/chapters/tta_rag.py", "Mock Slack": "src/chapters/slack_tools.py", "End-to-end plan": "E2E_QA_Pipeline.md"},
)

lesson(
    "LangGraph", "Run a workflow with a retry limit",
    "LangGraph runs a workflow as a graph. State holds the current values, nodes are functions that return changes, and edges select the next node. The retry example works with scripted outcomes and needs no model.",
    [
        ("play", "Run test", "Update state", "Read the next scripted outcome. Increase attempts and append the outcome to history. Return the changed fields."),
        ("loop", "Route", "Retry or stop", "On a pass, go to report. After a failure, return to run_test only while attempts is below three. This prevents an endless loop."),
        ("note", "Report", "Keep the history", "A pass after a failure is a candidate for flakiness. A persistent failure needs investigation. The final result alone hides this distinction."),
    ],
    "Python · graph wiring after defining State and node functions",
    'from langgraph.graph import START, END, StateGraph\n\nbuilder = StateGraph(State)\nbuilder.add_node("run_test", run_test)\nbuilder.add_node("report", report)\nbuilder.add_edge(START, "run_test")\nbuilder.add_conditional_edges("run_test", should_retry,\n                              ["run_test", "report"])\nbuilder.add_edge("report", END)\napp = builder.compile()',
    "The history is failed, failed, passed. What should the graph do next?",
    ["Report a pass on retry and preserve the failures", "Run a fourth attempt", "Report a clean first-time pass"],
    "A pass routes directly to report. History reveals the earlier failures. Compare the final project’s two saved builds, where test_products_load changes status. Two observations suggest a lead, not a proven cause.",
    "Use the simulator to run all three paths. In the recap, follow the first four graph examples, then identify where a checkpoint saves state, a human can pause the run and a model can classify a failure. Compare the Python and TypeScript final projects.",
    {"Hello graph": "recap/01_Hello_Graph.py", "Linear flow": "recap/02_Linear_Pipeline.py", "Branch": "recap/03_Conditional_Edge.py", "Retry loop": "recap/04_Loop_Retry.py", "Checkpoint": "recap/05_Memeory_Checkpoint.py", "Human review": "recap/06_Human_In_Loop.py", "Model node": "recap/07_LLM_Node.py", "Browser project": "src/Project_PW_FlakyFinder.py", "Minimal finder": "recap/Project_FlakyTestFinder_MIN.py", "Python final": "recap/Project_FlakyTestFinderFinal.py", "TypeScript final": "recap/ts/flakyTestFinderFinal.ts"},
)

lesson(
    "Job Tracker AI", "Test a local-first app end to end",
    "Apply the course to the bonus project. The job tracker stores a six-column board in the browser’s IndexedDB database. A good test shows that a change survives a reload and that a backup contains the same information.",
    [
        ("pencil", "Create", "Use sample data", "In a fresh test profile, create a fictional job with a distinctive company and role. Record its initial column."),
        ("edge", "Move", "Change one value", "Move the card from Wishlist to Applied. Reload the same browser profile and origin. Check that exactly one matching card remains."),
        ("file", "Export", "Check the backup", "Export the board as JSON. Confirm the company, role and new status. Try an import only in an empty test profile."),
    ],
    "Acceptance test · practice data",
    "Given one Wishlist card for Demo Labs / QA Engineer\nWhen I move it to Applied and reload the board\nThen Applied contains one matching card\nAnd Wishlist contains no matching card\nAnd the exported copy records the new status",
    "A second browser profile shows an empty board. What is the first explanation to check?",
    ["The data belongs to the original browser profile and origin", "The database automatically synchronizes every profile", "The card must have been deleted"],
    "This app uses local browser storage. Compare the same profile and origin first. Use a deliberate backup and import to test transfer.",
    "From the repository, enter Project_Job_TRACKERAI, install its packages with npm install and run npm run dev. Open the printed address. Run the sample test, collect the evidence and write a bug report only if the actual result differs.",
    {"Project guide": "README.md", "App source": "src/"},
)

# Short takeaways attached to the chapters that motivated them.
notes = {
    5: [("Keep the flow database", "Confirm the intended data volume before restarting LangFlow. Verify that the old flows remain available.", "2026-07-11-langflow-docker-volume-db-persistence.md")],
    7: [("Isolate the reranker", "Test one query and passage outside the app before changing the retrieval pipeline.", "2026-07-12-flagembedding-reranker-bypass.md")],
    8: [("Follow one source at a time", "Check a small sample through loading, chunking and citation before bringing in more sources.", "2026-07-18-qabuddy-multisource-rag.md")],
    10: [("Verify the installed API", "Run one small example against the installed library before writing the full integration.", "2026-07-25-verify-library-api-before-writing-against-it.md")],
    11: [("Document what exists", "Compare each example with the files students actually receive.", "2026-08-10-document-only-what-exists.md")],
    13: [("Validate every output", "If a provider cannot enforce a schema, validate the returned data inside the app.", "2026-08-29-crewai-provider-structured-output.md"),
         ("Budget the handoff", "Check the last agent’s input size. Pass only the fields it needs to avoid a truncated result.", "2026-08-29-crewai-sequential-token-squeeze.md")],
    16: [("Read the grading rule", "Confirm the fields and the score direction for each metric before interpreting a dashboard.", "2026-09-06-deepeval-framework-judge-semantics.md"),
         ("Identify both models", "Record the model answering and the model judging before comparing scores.", "2026-09-06-deepeval-groq-model-wiring.md")],
}
