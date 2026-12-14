// Each lesson connects a drawing to a runnable file, a prediction and a class exercise.
const lessons = [
{
 id:"overview", menu:"Overview", title:"What is LangGraph?", accent:"LangGraph", tag:"LangGraph workshop · 12 Python walkthroughs",
 lead:"LangGraph is a Python library for building workflows that run like a flowchart. Each box does a job, and the arrows tell your program where to go next.",
 board:"A login test", hint:"Follow a login test from start to finish.",
 alt:"Run a login test. If it passes, record the pass. If it fails, flag a possible bug. Both paths finish. The shared state holds the test name and its result.",
 section:"The three building blocks",
 points:[
 ["file","State","The data you carry along. Here it holds the test name and the result.","test = \"login\""],
 ["node","Node","A Python function that does one job, like running the test.","run_test(state)"],
 ["edge","Edge","An arrow that says what runs next. A decision can pick the arrow.","START → run_test"]
 ],
 story:"Imagine checking a login form. If the user reaches the dashboard, you record a pass. If the page stays put, you flag a possible bug. The pink diamond asks a question about the result. Only one arrow out of that diamond runs.",
 build:[
 ["Describe the data","Use a Python dictionary for the run. A TypedDict lists the fields your steps can share.","class State(TypedDict, total=False):\n    test: str\n    passed: bool\n    action: str"],
 ["Write a step","A node reads the state and returns an update. Here the result is a sample value so the class can try both paths.","def run_test(state):\n    return {\"passed\": True}"],
 ["Connect the steps","Register the functions as nodes. An ordinary edge always goes to the same place. A conditional edge calls a router to choose the next step.","graph.add_edge(START, \"run_test\")\ngraph.add_conditional_edges(\"run_test\", choose, [\"log_pass\", \"flag_bug\"])"],
 ["Compile and run","compile() prepares the graph. invoke() supplies the input, follows the arrows and returns the result.","app = graph.compile()\nprint(app.invoke({\"test\": \"login\"}))"]
 ],
 line:"A graph can run entirely in Python. Add a language model when a step needs to interpret text or choose a tool. The first seven lessons use ordinary functions.",
 q:"If the login test fails, will both actions run?",a:"Only Flag bug runs. The router reads passed = False and chooses that branch. Two unconditional edges would schedule both nodes, leading to a conflict because both update action.",
 try:"Change True to False in run_test. Before running it again, predict the new value of action.",
},
{
 id:"hello", menu:"Your first graph",title:"Your first graph",accent:"first graph",tag:"Foundations",
 lead:"Start with one function. Give it a tester’s name and let it add a greeting. That is enough to build a complete LangGraph workflow.",
 board:"Say hello",hint:"Watch the greeting appear without losing the name.",
 alt:"START sends the tester’s name to greet. The node adds a greeting and reaches END. Both fields remain in state.",
 section:"From a name to a greeting",
 points:[
 ["file","Define the state","TypedDict describes the fields. With total=False, the greeting can arrive later.","tester · greeting"],
 ["node","Add the node","The function reads tester and returns a dictionary with just the new greeting.","graph.add_node(\"greet\", greet)"],
 ["edge","Draw two edges","Connect the entry point to greet, then connect greet to the finish.","START → greet → END"]
 ],
 story:"Think of a test report that already contains the tester’s name. A second step writes a greeting on the same report. LangGraph keeps the old field and adds the new one.",
 build:[
 ["Name the data","The class describes the fields. The object you pass to the graph is a regular dictionary.","class State(TypedDict, total=False):\n    tester: str\n    greeting: str"],
 ["Return a change","Read one field and return another. Keeping the function this small makes it easy to test by itself.","def greet(state):\n    return {\"greeting\": f\"Hello {state['tester']}, your first graph ran.\"}"],
 ["Register and connect","The quoted name is how an edge refers to this node. The unquoted greet is the Python function.","graph = StateGraph(State)\ngraph.add_node(\"greet\", greet)\ngraph.add_edge(START, \"greet\")\ngraph.add_edge(\"greet\", END)"],
 ["Send in an input","Build the runnable app once. Call it again with a different tester any time.","app = graph.compile()\nresult = app.invoke({\"tester\": \"Pramod\"})"]
 ],
 line:"START and END are special markers. The only function you have to write here is greet. Uncomment the last line of the script to print your graph as Mermaid diagram text.",
 q:"The function only returns greeting. Can we still read tester at the end?",a:"Yes. The update adds greeting and leaves tester in place. If the node returned a different value for tester, it would replace that field by default.",
 try:"Replace Pramod with your own name. Print result before printing either field, then point out the two keys."
},
{
 id:"pipeline",menu:"Sequential steps",title:"Run steps in order",accent:"in order",tag:"Foundations",
 lead:"A test usually has three parts. Prepare the browser, run the check, then clean up. Connect those steps in the order you want them to run.",
 board:"The test lifecycle",hint:"Watch each step add one field to the test record.",
 alt:"START leads to setup, execute, teardown and END. Each node adds a field without deleting the others.",
 section:"One record, three updates",
 points:[
 ["browser","Set up","Record which browser the test will use.","browser = \"chromium\""],
 ["play","Execute","Add the test result to the same record.","status = \"passed\""],
 ["check","Clean up","Record that the browser was closed.","cleaned_up = True"]
 ],
 story:"Imagine three people filling in one test report. Each person writes one field. In this simulation, a string stands in for the browser and a Boolean records cleanup. The script never launches a browser.",
 key:"for update in app.stream({\"test\": \"login\"}, stream_mode=\"updates\"):\n    print(update)",
 focus:"Use stream to see each change", explain:"invoke returns the final state. With stream_mode=\"updates\", each event names the node and shows its changes. A missing field in an update is still available in the state.",
 line:"This diagram describes the normal path. If execute raises an exception, a later edge alone cannot guarantee cleanup. Real browser code should close resources with a context manager or a finally block.",
 q:"Why doesn’t the last printed update include the browser name?",a:"The stream is showing just what teardown changed. The browser is still there. Use app.invoke({\"test\": \"login\"}) to start a separate run and inspect its final dictionary.",
 try:"Add an extra field called screenshot to State. Have execute return a sample filename along with status and inspect the second update."
},
{
 id:"routing",menu:"Conditional edges",title:"Choose the next step",accent:"next step",tag:"Foundations",
 lead:"A passed test, a failed test and an inconsistent test need different actions. A conditional edge reads the result and chooses one path.",
 board:"Route a test result",hint:"Choose a status and predict which action will run.",
 alt:"Read the test result. A router selects log pass for passed, draft bug for failed or quarantine for flaky. All three lead to END.",
 section:"Three possible outcomes",
 points:[
 ["check","Passed","Record a green result on the team dashboard.","passed → log_pass"],
 ["bug","Failed","Prepare a bug report for investigation.","failed → file_bug"],
 ["loop","Flaky","A test sometimes passes and sometimes fails under the same conditions. Set it aside for review.","flaky → quarantine"]
 ],
 story:"A router works like a signpost. The signpost gives directions. The destination node does the work. Quarantine means tracking the unreliable test separately while someone investigates it.",
 key:"routes = {\"passed\": \"log_pass\", \"failed\": \"file_bug\", \"flaky\": \"quarantine\"}\ngraph.add_conditional_edges(\"read\", choose, routes)",
 focus:"Map a result to a node",explain:"After read finishes, choose returns a status such as failed. LangGraph finds that key in routes and runs file_bug. The diamond in the drawing represents this choice. It does not require an extra add_node call.",
 line:"This example accepts three known labels and prints proposed actions. It never creates a Jira ticket or moves a test.",
 q:"What happens if you replace the decision with three ordinary outgoing edges?",a:"All three destinations would be scheduled. In this example each would write action in the same step, causing a conflicting update. Lesson 5 shows how to combine parallel results.",
 try:"Add a skipped status, a review_skip node and its entry in routes. Try it with a fourth input."
},
{
 id:"retry",menu:"Loops & retries",title:"Retry with a limit",accent:"a limit",tag:"Foundations",
 lead:"An arrow can point back to a step you already ran. That creates a loop. Count every attempt so a test that keeps failing can still finish.",
 board:"Retry a login test",hint:"The first try counts. Three attempts allow two retries.",
 alt:"Run the test, then check whether it failed and fewer than three attempts have run. If so, loop back. Otherwise report the outcome and stop.",
 section:"How the loop stops",
 points:[
 ["play","Run once","Start at zero. Increase attempts by one each time the test runs.","attempts = i + 1"],
 ["loop","Decide","Try again only after a failure and while there are attempts left.","attempts < 3"],
 ["file","Report","A first pass, a pass after a failure and three failures produce different verdicts.","fail → fail → pass"]
 ],
 story:"The login redirect times out twice and succeeds on the third attempt. The sample calls this flaky. If all three attempts fail, record the failure and investigate. A failing test alone does not tell you which part of the system is broken.",
 key:"if state[\"result\"] == \"failed\" and state[\"attempts\"] < MAX_ATTEMPTS:\n    return \"run_test\"\nreturn \"report\"",
 focus:"Give the loop an exit",explain:"The node records the outcome before the router checks it. A pass ends the loop immediately. A third failure also ends it because the counter has reached the limit.",
 line:"recursion_limit is a second safeguard that limits graph steps. Exceeding it raises GraphRecursionError. Count test attempts separately so the report can still run.",
 q:"If the first attempt passes, how many more times will run_test execute?",a:"Zero. The failure condition is false, so the next step is report. The cap only limits how many attempts can run.",
 try:"Change all three entries in outcomes to failed. Then put passed first. Compare the number of lines and the final verdict."
},
{
 id:"parallel",menu:"Parallel steps & reducers",title:"Run checks in parallel",accent:"in parallel",tag:"Foundations",
 lead:"The API, interface and performance checks can start together. A reducer is the rule that combines their results into one list.",
 board:"Three suites, one report",hint:"All three checks run in the same graph step.",
 alt:"START branches to API, UI and performance in parallel. Their lists combine in results. A summary waits for all three before END.",
 section:"Split, combine, summarize",
 points:[
 ["split","Fan out","Three arrows from START schedule three independent suites together.","START → API, UI, Perf"],
 ["file","Reduce","Each node returns a one-item list. Adding lists keeps all the entries.","[\"API\"] + [\"UI\"]"],
 ["join","Wait for all","Once every suite has reported, one node can count the results.","3 suites reported"]
 ],
 story:"Ask three testers to check different parts of a release. Each sends one result. You need all three slips of paper before you can write the summary.",
 key:"results: Annotated[list[str], operator.add]\n# ...\ngraph.add_edge([\"api\", \"ui\", \"performance\"], \"summarize\")",
 focus:"Tell LangGraph how to merge",explain:"Annotated attaches a reducer to results. Here operator.add joins lists. The edge with a list of sources waits for every named source. The example sorts the names for a predictable display.",
 line:"If two nodes write the same ordinary field in one step, LangGraph can raise InvalidUpdateError. Define a reducer for that field or give the branches different fields.",
 q:"Do you need a reducer if each suite writes a different key?",a:"No. There is no collision between, for example, api_result and ui_result. A reducer is useful when several updates must be combined into the same field.",
 try:"Temporarily change the results annotation to list[str] and run the program. Read the update error, then restore operator.add."
},
{
 id:"memory",menu:"Checkpoints & memory",title:"Remember earlier runs",accent:"earlier runs",tag:"Memory & agents",
 lead:"A checkpointer saves a snapshot of a run. The thread ID tells LangGraph which history to open the next time you call the graph.",
 board:"Two separate histories",hint:"Watch three nightly runs and one smoke run.",
 alt:"Each call goes from START to record to END. A checkpointer stores a list for nightly and a separate list for smoke. After four calls the lists contain three runs and one run.",
 section:"What gets remembered?",
 points:[
 ["file","Checkpoint","A snapshot of state and execution progress is saved at a step boundary.","InMemorySaver()"],
 ["tag","Thread ID","Use one ID for the nightly suite and another for a short smoke test.","nightly ≠ smoke"],
 ["search","Inspect","Read the latest values for a given history without running another test.","app.get_state(config).values"]
 ],
 story:"Think of two lab notebooks. Write in the nightly notebook three times. When you open the smoke notebook for the first time, its first entry is still run #1.",
 key:"app = graph.compile(checkpointer=InMemorySaver())\nnightly = {\"configurable\": {\"thread_id\": \"nightly\"}}\napp.invoke({\"runs\": []}, nightly)",
 focus:"Use the same saver and thread",explain:"The reducer adds the new run to the list already stored under that ID. Supplying an empty list adds nothing, so previous entries survive. A new input starts another trip through the graph using that stored state.",
 line:"InMemorySaver holds data only while this saver exists in the Python process. Use persistent storage such as a SQLite or Postgres checkpointer if you need to restart the process.",
 q:"If you call the nightly thread again after the smoke test, which number is next?",a:"Run #4. The smoke test wrote to a different thread. Changing the thread ID selects a different history.",
 try:"Invoke the smoke thread twice more. Print app.get_state(smoke).values, then check that nightly still has three runs."
},
{
 id:"approval",menu:"Human approval",title:"Pause for approval",accent:"approval",tag:"Memory & agents",
 lead:"Before setting aside unreliable tests, ask a person. An interrupt pauses the graph, and a reply lets it continue on the same thread.",
 board:"Ask the QA lead",hint:"Run the demo, then decide what to do with two tests.",
 alt:"Detect two flaky tests, pause to ask the lead for approval, then quarantine or keep the tests and end.",
 section:"A human in the loop",
 points:[
 ["search","Detect","Collect the tests that need a decision.","login · search"],
 ["pause","Pause","Send the question to the caller. The checkpointer keeps enough information to resume.","interrupt(question)"],
 ["play","Resume","Send the answer using the same thread ID. The router chooses the action.","Command(resume=\"yes\")"]
 ],
 story:"The team lead may want to keep an unreliable test in the main suite because it checks an important feature. Put the approval before any change. The classroom script uses a prepared reply and only records the decision.",
 key:"paused = app.invoke({}, config)\nprint(paused[\"__interrupt__\"][0].value)\nfinal = app.invoke(Command(resume=\"yes\"), config)",
 focus:"Continue the paused run",explain:"The first call returns the question. When you resume, the interrupted node starts again from the top, and interrupt returns your reply. The code after it can now use that answer.",
 line:"Code before interrupt can run again. Put one-time actions such as creating a ticket in a later node or make them safe to repeat.",
 q:"Why must the second call use the same thread ID?",a:"That ID points to the saved pause. A different thread will not resume this decision, even if you give it the same answer.",
 try:"Replace the prepared answer with input().strip().lower(). Run twice, once with yes and once with no. Compare the two final actions."
},
{
 id:"model",menu:"Classify a failure",title:"Route a model reply",accent:"model reply",tag:"Memory & agents",
 lead:"A large language model can read a failure log and suggest a category. This lesson uses prepared replies so the class can test the routing logic without a model or API key.",
 board:"Who should investigate?",hint:"Choose a sample log. The model reply is simulated.",
 alt:"A classifier reads a log and returns one of four categories. The router recommends reviewing the product, fixing the test, checking the environment or investigating retries.",
 section:"Turn a log into an action",
 points:[
 ["file","Read the evidence","The login button exists, but the selector used by the test has changed.","Login button ID changed"],
 ["ai","Ask for a label","A structured reply must contain a category and a reason. This sample suggests a test issue.","category = \"test_bug\""],
 ["edge","Route the result","The graph maps the label to a known destination that suggests what to check.","test_bug → Fix the test"]
 ],
 story:"Imagine a queue of failed checks. The product team investigates a wrong total, the test author fixes a locator, the operations team checks a server outage, and the QA team investigates a possible flake.",
 key:"class Triage(BaseModel):\n    category: Literal[\"product_bug\", \"test_bug\", \"environment\", \"flaky\"]\n    reason: str",
 focus:"Validate the category first",explain:"The Triage schema accepts four labels and requires a reason. The sample lookup supplies a category and reason for each known log. The classifier validates the reply before a router chooses the corresponding action.",
 line:"A valid label can still be wrong. Check the log and reproduce the problem before acting on the recommendation.",
 q:"If a model answers with a fifth category, such as unknown, what should happen?",a:"It fails the four-label schema. In a real workflow you could catch that validation error and send the case to a person. This classroom graph has no fifth route.",
 try:"Use the sample log Staging database offline. Predict both the category and the action before you run the script."
},
{
 id:"tools",menu:"The ReAct agent loop",title:"Let an agent use tools",accent:"use tools",tag:"Memory & agents",
 lead:"A tool is a function the model can request. In a ReAct loop, the agent requests evidence, reads the result and decides whether to ask for more or answer.",
 board:"Is login flaky?",hint:"The agent uses a real Python tool with a scripted request.",
 alt:"The agent asks for a tool. ToolNode looks up test history and returns to the agent. A final reply with no tool request reaches END.",
 section:"Ask, observe, answer",
 points:[
 ["ai","Request","The agent names a tool and supplies its arguments. MessagesState keeps the conversation.","history(\"login\")"],
 ["tool","Use a tool","ToolNode runs the requested Python function and adds its result as a tool message.","pass, fail, pass"],
 ["loop","Decide again","The agent sees the evidence. A reply with no further tool calls ends this loop.","Possible flake"]
 ],
 story:"A teammate asks whether login is unreliable. Guessing would be easy. Looking up the last three runs is more useful. A mix of passes and failures on the same build is a reason to investigate flakiness.",
 key:"graph.add_node(\"tools\", ToolNode([history]))\ngraph.add_conditional_edges(\"agent\", tools_condition, [\"tools\", END])\ngraph.add_edge(\"tools\", \"agent\")",
 focus:"The agent is two nodes and a loop",explain:"tools_condition checks the latest AI message for a tool request. The classroom file creates the request itself, then runs the real tool through ToolNode.",
 line:"The model can request tools several times. Keep a step limit and decide how to handle a run that exceeds it. The classroom limit of eight is a graph-step budget.",
 q:"Why does the arrow from tools return to the agent?",a:"The tool supplies evidence. The agent still needs to interpret that evidence and decide whether to answer or request another tool.",
 try:"Change the HumanMessage content from login to checkout. Compare its three failures with the mixed login history."
},
{
 id:"analyzer",menu:"Flaky test analyzer",title:"Compare two test runs",accent:"two test runs",tag:"Projects",
 lead:"Run the same suite twice on the same build. Compare the results in Python, ask about any changes, then write a report. An optional sample note suggests what to investigate.",
 board:"Find a possible flake",hint:"Watch the counts stay the same after your decision.",
 alt:"Load two runs, compare shared tests, and skip to the report if none changed. Otherwise ask for approval, optionally add notes and write the report.",
 section:"Read the evidence first",
 points:[
 ["loop","Login changed","A pass followed by a failure makes login a possible flake.","pass → fail"],
 ["bug","Two failed twice","Both cart and pay failed in each run. Track these separately.","fail → fail"],
 ["file","Keep the count","Approval changes the decision. A note adds a suggestion. Neither changes the evidence.","1 changed · 2 repeated"]
 ],
 story:"Start with three named tests and compare the ones present in both runs. A change is a clue. Check that the code, input and environment were comparable before calling a test flaky.",
 key:"shared = a.keys() & b.keys()\nchanged = sorted(t for t in shared if a[t] != b[t])\nfailed = sorted(t for t in shared if a[t] == b[t] == \"fail\")",
 focus:"Count first, explain later",explain:"If nothing changed, compare sends the run straight to report. Otherwise ask records an approval decision, then the notes setting chooses whether explain runs. The classroom script uses only pass and fail.",
 line:"Login gets a different result on the second run. A reviewer can approve a follow-up without changing any files. The script records that decision and prints a summary.",
 q:"If you decline quarantine, how many tests changed?",a:"One. Your reply changes approved, not the comparison. Notes can still appear because their switch is independent of the approval.",
 try:"Change login in the second run to pass. The approval and explanation should both be skipped. Check whether the two repeat failures remain."
},
{
 id:"project",menu:"Ticket to test report",title:"From ticket to test report",accent:"test report",tag:"Final project",
 lead:"Start with one requirement. Turn it into a test, review it, check the result and write an HTML report. Seven nodes bring the earlier lessons together.",
 board:"The QA pipeline",hint:"A missing action sends the plan back for one rewrite.",
 alt:"Fetch the ticket, analyse it, plan and review. Rewrite at most once. Execute the plan and triage failures. With or without triage, write a report.",
 section:"Follow one cart requirement",
 points:[
 ["file","Read the ticket","Fetch and analyse the requirement. Adding one item should make the cart count 1.","Expected count = 1"],
 ["loop","Plan and review","The first draft forgot to add the item. The reviewer requests one rewrite.","Add item. Check count = 1"],
 ["search","Run and report","An observed zero sends the run to triage. The final node writes the report.","class-report.html"]
 ],
 story:"The small project runs entirely on your computer. It uses a sample ticket, a fixed review rule and a simulated cart count. It writes class-report.html in the folder where you run the script. Running it again replaces that practice report.",
 key:"if state[\"feedback\"] and state[\"reviews\"] < 2:\n    return \"plan\"\nreturn \"execute\"",
 focus:"Two decisions control seven steps",explain:"The first router allows one rewrite. The second checks for failures after execution. A failure goes through triage to suggest an investigation. A passing run goes straight to write_report. Both paths finish with a report.",
 line:"Each of the seven nodes has one job. Test the two routers on their own by passing sample states. Check both outcomes before rerunning the whole graph.",
 q:"If the plan needs a rewrite and the final test passes, which nodes repeat and which is skipped?",a:"Plan and review run twice. Execution runs once, triage is skipped, and write_report still runs. This is why a good graph makes its exit paths explicit.",
 try:"Change observed to 1, rerun the script and open class-report.html. Explain why the review count stayed at two even though triage disappeared."
}];

const scenarios = [
 ["Test passes","Test fails"], ["Pramod","Asha"], [], ["Passed","Failed","Flaky"], ["Pass on third try","Fail all three","Pass first try"], [], [], [],
 ["Button ID changed","Database offline","Wrong cart total","Passed on retry"], ["Login","Checkout"], ["Changed + notes","Changed, no notes","No change"], ["Test fails","Test passes"]
];

function stepsFor(i,s) {
 const start = ["start","START marks where the run begins."];
 const end = ["end","END returns the final state to the caller."];
 const login = s ? "False" : "True", name=s ? "Asha" : "Pramod";
 switch(i){
 case 0:return [["start","Start with one input, the test name “login”.","test = \"login\""],["run","The run_test node records the result.", "passed = "+login],["question","The router reads passed and follows the "+(s?"No":"Yes")+" arrow.","passed = "+login],[s?"fail":"pass",s?"Flag the failure for review. The pass branch is skipped.":"Record a pass. The bug branch is skipped.","passed = "+login],["end","The graph returns the test name, result and chosen action.","passed = "+login]];
 case 1:return [["start","Supply the tester’s name.",name],["greet","greet reads tester and returns a new greeting.","Hello "+name+"!"],["end","The state now contains both tester and greeting.",name+" + greeting"]];
 case 2:return [start,["setup","setup records the browser.","browser = chromium"],["execute","execute adds the test result.","status = passed"],["teardown","teardown records that cleanup finished.","cleaned_up = True"],["end","The final state holds the test name and all three updates.","4 fields"]];
 case 3:return [start,["read","Read the result and make its letters lowercase."],["question","The router sees “"+scenarios[i][s].toLowerCase()+"”."],[["pass","Log the pass on the dashboard."],["fail","Draft a bug for the team to review."],["flaky","Set this test aside for review."]][s],end];
 case 4:{
 let out=[start];
 for(let n=1;n<=3;n++){
   const passed=s===2 || (s===0 && n===3), retry=!passed&&n<3;
   out.push(["run","Attempt "+n+(passed?" passed.":" failed."),"attempts = "+n],["question",passed?"A pass stops the loop.":retry?"A retry is available. Go back to run_test.":"No attempts left. Stop the loop.","attempts = "+n]);
   if(!retry)break;
 }
 return out.concat([["report",["A pass after failures is marked flaky.","Three failures. Investigate the cause.","A pass on the first try. No retry needed."][s],["Flaky","Still failing","Passed first time"][s]],end]);
 }
 case 5:return [start,["api ui perf","All three branches run in the same step.","3 updates"],["list","The reducer joins their three one-item lists.","API + UI + Perf"],["summary","The summary can now use every result.","3 suites reported"],end];
 case 6:return [start,["record nightly","The first nightly call saves run #1.","nightly = 1"],["record nightly","The second call reuses the nightly ID.","nightly = 2"],["record nightly","Nightly now has three saved entries.","nightly = 3"],["record smoke","The smoke thread starts its own history.","smoke = 1"],["end","Nightly still has three entries. Smoke has one.","3 nightly · 1 smoke"]];
 case 7:return [start,["detect","Two tests need a review, login and search."],["ask","Quarantine the two flaky tests?",null,"ask"],["question","The resumed node returns your decision."],["yes","Set the two tests aside for review."],end];
 case 8:return [start,["classify","Read the sample failure log and return a structured reply."],["question","The router reads the label "+["test_bug","environment","product_bug","flaky"][s]+"."],[["test","Check the outdated locator."],["env","Check the staging database."],["product","Investigate the total calculation."],["flaky","Compare the retry results."]][s],end];
 case 9:return [start,["agent","The agent requests history for "+(s?"checkout.":"login.")],["question","There is a tool call. Follow Yes."],["tools","The tool returns "+(s?"three failures.":"pass, fail, pass.")],["agent",s?"The agent reports consistent failures.":"The agent flags a possible flake."],["question","The last reply has no tool call. Follow No."],["end","The caller receives the answer and message history."]];
 case 10:return [start,["load","Read two sets of test results."],["compare",s===2?"No changes. Two tests failed twice.":"Login changed. Cart and pay failed twice."],["question",s===2?"Nothing changed. Skip the review.":"A changed test needs a human decision."],...(s===2?[]:[["ask","Approve quarantine for login?",null,"ask"],["notes",s===0?"Notes are on. Add a suggestion.":"Notes are off. Go to the report."],...(s===0?[["explain","Suggest checking the login timing."]]:[])]),["report",s===2?"No changes and two repeat failures.":"One change and two repeat failures."],end];
 case 11:return [start,["fetch","Read the sample ticket for adding a cart item."],["analyse","The expected cart count is one."],["plan","The draft checks the count but omits the action."],["review","The reviewer requests the missing action."],["plan","Rewrite once. Add one item, then check the count."],["review","Both steps are now present. Run the test."],["execute",s?"Observed 1. The test passes.":"Observed 0. The test fails."],...(s?[]:[["triage","Check the cart count and the locator."]]),["report","Write class-report.html with the result."],end];
 }
}
