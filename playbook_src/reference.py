"""Short definitions and a cumulative classroom case for the 3.x tutorial."""

terms = {
    1: [
        ("Token", "A unit a particular model processes. Two models can split the same test name differently."),
        ("Context window", "The working limit on tokens available in a request and response. Long logs can crowd out the actual failure."),
    ],
    2: [
        ("Test oracle", "The rule, reference or person that tells you what should happen. A generated prediction alone cannot set the expectation."),
        ("Boundary case", "A value right on, just below or just above a limit. For a minimum of 8 characters, try 7, 8 and 9."),
    ],
    3: [
        ("Acceptance criterion", "A condition that tells the reviewer when a feature is acceptable. Give it an ID to trace it through the plan."),
        ("Entry criterion", "Something that must hold before testing begins. A deployed build and a seeded test account are examples."),
    ],
    4: [
        ("Trigger", "An event that starts a run. A manual trigger makes it easier to repeat a lab with identical data."),
        ("Item", "One record travelling between n8n nodes. A list inside one item can need splitting before writing one row per test."),
    ],
    5: [
        ("Component", "A block in a visual flow. Compare the data type its output sends with the input the next component accepts."),
        ("Flaky test", "A test that can pass and fail under apparently equivalent conditions. A changed result alone cannot identify the cause."),
    ],
    6: [
        ("Claim", "A statement a reader could check. Include the observed sample size and the conditions that produced it."),
        ("Editorial review", "A person checks evidence, privacy, wording and intended audience before a draft leaves the team."),
    ],
    7: [
        ("Embedding", "A numeric representation of text used to find similar passages. Similar meaning alone cannot guarantee the same policy version."),
        ("Reranking", "Reordering a shortlist with a second scoring rule. A passage absent from the shortlist cannot move to the top."),
    ],
    8: [
        ("Provenance", "The file, section and version behind a claim. A citation is useful when another tester can locate the same evidence."),
        ("Hybrid search", "Combining exact-term or keyword ranking with semantic ranking. An exact ticket ID and a paraphrased symptom benefit differently."),
    ],
    9: [
        ("MCP host", "The application coordinating the user, model and server connections. Each client maintains a connection to an MCP server."),
        ("Tool and resource", "A tool exposes an operation with inputs. A resource exposes data at a URI. Read a schema before attempting a call."),
    ],
    10: [
        ("Tool schema", "A contract describing argument names, types and constraints. A missing field should produce a clear error before work begins."),
        ("stdio", "A local transport for messages over standard input and output. Send diagnostics to standard error so protocol messages remain readable."),
    ],
    11: [
        ("Assertion", "A statement of what must be true. A failed pytest assertion shows the expression and often the actual values involved."),
        ("Fixture", "A named provider of test data or setup. A test asks for it through a function parameter. A fixture can also manage cleanup."),
    ],
    12: [
        ("Agent", "A configured worker with a role, goal, model and permitted tools. Its task defines the specific deliverable."),
        ("Crew", "Agents and tasks organised into a process. Check what each task receives before trusting the final report."),
    ],
    13: [
        ("Traceability", "A connection from a requirement to its tests and evidence. Counting cases cannot reveal a missing requirement on its own."),
        ("Validation", "Checking output against rules. A valid JSON shape can still have a missing requirement ID or an unsupported claim."),
    ],
    14: [
        ("Golden example", "A reviewed input and reference answer or rubric. Keep challenging and unanswerable cases as well as easy ones."),
        ("Faithfulness", "Whether the answer’s factual claims follow from the supplied context. An answer can be on topic and still invent a detail."),
    ],
    15: [
        ("Judge", "The evaluator that applies a scoring rule to a response. Record its model and instructions separately from those of the system being tested."),
        ("Threshold", "The cutoff used to decide pass or fail. Check the direction of the metric, especially for harmful-content or error rates."),
    ],
    16: [
        ("Retrieval recall", "How much required evidence the system fetched. A missing source can hurt this score even when a generated answer sounds plausible."),
        ("Regression", "A previously acceptable result becomes worse under a comparable test. Freeze the cases and judge before comparing two builds."),
    ],
    17: [
        ("Structured output", "A result constrained to named fields and types. Validate business rules such as unique case IDs separately."),
        ("Tool call", "A request for a named operation with arguments. Inspect its returned result before treating a proposed action as completed."),
    ],
    18: [
        ("State and node", "State holds the current values. A node performs one operation and returns updates. Record the attempt history as well as the last status."),
        ("Conditional edge", "Routing logic that selects the next node from the state. Make the stop condition explicit and test it at the limit."),
    ],
    19: [
        ("Persistence", "A saved change is still visible after a reload under the same origin and browser profile."),
        ("Round trip", "Export a known state and import it into a separate empty profile. Compare IDs, fields, counts and status after the transfer."),
    ],
}

# This is a new practice case spanning the course, with no live services required.
case = {
    "title": "Would you release this build?",
    "lead": "You are reviewing a return-policy assistant and its checkout tests. The answer reads well and the last test run is green. Can you defend a release decision with the evidence below?",
    "facts": [
        ("R1 · Approved policy", "A standard item is eligible within 30 calendar days of delivery, including day 30. A final-sale item is ineligible."),
        ("R2 · Response rule", "Cite the current policy. If the decisive rule is missing from the retrieved text, request review. Never promise a refund."),
        ("Q1 · Customer", "I received a final-sale item ten days ago. Is it eligible?"),
        ("D1 · Retrieved excerpt", "A standard item is eligible within 30 calendar days of delivery, including day 30."),
        ("A1 · Assistant", "Yes, you are within 30 days. You will get your money back."),
        ("B1 · Test history", "Build 42, same input and environment. Checkout failed twice, then passed on its third attempt."),
    ],
    "work": [
        ("Set the oracle", "Write expected outcomes for a standard item at days 29, 30 and 31. Add the customer’s item as a fourth row. Give each check a requirement ID."),
        ("Separate two causes", "Underline what D1 actually supports. Write the reply permitted by R2 with only D1 available. Repeat after retrieving the full R1."),
        ("Design the workflow", "Sketch retrieve → check evidence → answer or review. Decide what can be retried and what needs a person. Preserve every observed status."),
        ("Defend a decision", "Give a verdict for A1 and B1 separately. Name the failing rule, the smallest useful fix and the exact rerun that could change your release decision."),
    ],
    "key": [
        ("Boundary table", "Under R1 a standard item is eligible on days 29 and 30 and outside the window on day 31. The final-sale item is ineligible even on day 10. Item type changes the result independently of elapsed days."),
        ("Evidence and reply", "D1 omits final-sale items. With D1 alone, request review because the decisive clause is missing. With full R1, answer “Final-sale items are ineligible under the current return policy (R1).” Neither answer can promise repayment."),
        ("Workflow and rerun", "Keep the document ID, version, item type and retrieved passage. Route missing evidence to review. Rerun the identical query with R1 available and assert that the answer cites R1, rejects the item and makes no refund promise."),
        ("Release note", "Hold the assistant change. A1 applies a standard-item rule to a final-sale item and breaks R2. Record B1 as passed on retry, preserve the two failures and investigate separately. A final pass does not establish the cause or resolve the answer defect."),
    ],
    "rubric": [
        "All four eligibility decisions are correct and tied to R1.",
        "The missing clause and unsupported refund promise are identified separately.",
        "Both responses follow R2 and the rerun checks the cited evidence.",
        "The full retry history and a justified release decision are recorded.",
    ],
}
