// Each lesson occupies four A4 sheets. The exporter checks text, links and fit.
function bookSection(kicker, title, body, kind=""){
  return {kicker,title,body,kind};
}
function printStart(){
  const cover=bookSection("AI Tester Blueprint 3.x","From a requirement to a release decision",`
    <p class="p-lead">A practical course for QA engineers. Start with one test idea, build a workflow around it and check the evidence before trusting the result.</p>
    ${board(homeSteps,"",true)}
    <h2>How to use these pages</h2>
    <div class="p-list">${[
      ["Understand","Read the example and point to the input, decision and outcome on the sketch. State what counts as reliable evidence."],
      ["Practise","Work through four steps. Predict what will happen before reading each check. Use the next step only after you can explain the current result."],
      ["Investigate","Try the independent case. Use the troubleshooting notes to test one explanation at a time, then compare with the worked solution."],
      ["Apply","Finish with the two-page release review. Give separate verdicts for an AI answer and a browser test that changed status."],
    ].map(([a,b],i)=>`<div><span>${num(i+1)}</span><p><b>${a}.</b> ${b}</p></div>`).join("")}</div>
    <h2>Running a class</h2>
    <p>Start with five minutes of predictions and ten minutes on the diagram. Give pairs fifteen minutes to run the lab. Use another ten to investigate a failure. Collect an individual answer in the final five minutes.</p>
    <div class="p-note"><b>Keep the companion files nearby.</b> Open AI-Tester-Blueprint-3x.html for interactive diagrams, notes and the Python book. Download Lab files to get the worksheets. Use the included examples for dry runs. Live projects may need local setup or accounts. Use sample data and keep keys private.</div>`,"cover");
  const contents=bookSection("Course map","Find your lesson",`
    <p>A chapter begins with the concept, continues through two lab sheets and ends with a practical review. Select a row to jump to its first page.</p>
    <div class="p-contents">${lessons.map((l,i)=>`<div class="p-link"><b>${l.id===19?"★":num(l.id)}</b><b>${esc(l.title)}</b><span>${esc(l.goal)}</span><b>${3+i*4}</b></div>`).join("")}
      <div class="p-link"><b>✓</b><b>Final project</b><span>${esc(project.title)}</span><b>79</b></div></div>
    <div class="p-note"><b>Companion workshops.</b> In the course HTML, open Chapter 11 for the Python book or Chapter 18 for twelve LangGraph walkthroughs. Both can be saved separately.</div>`,"contents");
  return [cover,contents];
}
function printLesson(l){
  const lab=l.lab;
  const step=([title,body,example,expected],i)=>`<div class="p-step">
    <h2><span>${num(i+1)}</span> ${esc(title)}</h2>
    <p>${esc(body)}</p><pre>${esc(example)}</pre><div class="p-check"><b>Check</b> · ${esc(expected)}</div></div>`;
  const key=name(l.id)+"  /  "+l.title;
  const opening=bookSection(name(l.id)+"  /  Concept",l.title,`
    <p class="p-lead">${esc(l.intro)}</p>${board(l.steps,l.goal,true)}
    <div class="p-list">${l.steps.map(([m,label,,detail],i)=>`<div><span>${num(i+1)}</span><p><b>${esc(label)}.</b> ${esc(detail)}</p></div>`).join("")}</div>
    <h2>How it works</h2><p>${esc(lab.why)}</p>${explain(l.terms)}
    <h2>${esc(l.label)}</h2><pre>${esc(l.example)}</pre>`);
  const first=bookSection(key,"Guided lab · Steps 1–2",`
    <div class="p-note"><b>What you’ll build</b> · ${esc(lab.outcome)}</div>
    <h2>Before you start</h2><p>${esc(lab.setup)}</p>${step(lab.steps[0],0)}${step(lab.steps[1],1)}`);
  const second=bookSection(key,"Guided lab · Steps 3–4",`
    ${step(lab.steps[2],2)}${step(lab.steps[3],3)}
    <div class="p-quiz"><h2>Check your understanding</h2><p><b>${esc(l.question)}</b></p>
    ${l.choices.map((c,i)=>`<p><b>${"ABC"[i]}</b> &nbsp; ${esc(c)}</p>`).join("")}</div>
    <h2>Practise with the project</h2><p>${esc(l.practice)}</p>`);
  const review=bookSection(key,"Troubleshooting & practice",`
    <div class="p-list">${lab.trouble.map(([symptom,fix])=>`<div><span>?</span><p><b>${esc(symptom)}</b><br>${esc(fix)}</p></div>`).join("")}</div>
    <h2>Independent challenge</h2><p>${esc(lab.challenge)}</p>
    <div class="p-check"><b>Worked solution</b> · ${esc(lab.solution)}</div>
    <h2>Teaching prompt</h2><p>${esc(lab.teacher)}</p>
    <div class="p-note"><b>Quiz answer ${ "ABC"[l.answer] }</b> · ${esc(l.why)}</div>
    ${l.notes.map(([title,detail,url])=>`<p class="p-extra">${external(title,url)} · ${esc(detail)}</p>`).join("")}
    <h2>Open the class files</h2><div class="p-files">${[["Project",l.folder],...Object.entries(l.links)].map(([title,url])=>external(title,url)).join(" &nbsp; · &nbsp; ")}</div>`);
  return [opening,first,second,review];
}
function printProject(){
  return [
    bookSection("Final project  /  Evidence",project.title,`<p class="p-lead">${esc(project.lead)}</p>${explain(project.facts)}
      <h2>Your review</h2><div class="p-list">${project.work.map(([title,q],i)=>`<div><span>${num(i+1)}</span><p><b>${esc(title)}.</b> ${esc(q)}</p></div>`).join("")}</div>
      <div class="p-note">Submit your decision and the supporting evidence before opening the worked review. The course HTML has a writing space for each question.</div>`),
    bookSection("Final project  /  Instructor key","Worked release review",`
      <div class="p-list">${project.key.map(([t,body],i)=>`<div><span>${num(i+1)}</span><p><b>${esc(t)}.</b> ${esc(body)}</p></div>`).join("")}</div>
      <h2>How to assess the review</h2><p>Give one point for each demonstrated criterion. Highlight the evidence supporting each point. Rework any missing or unsupported claim.</p>
      ${project.rubric.map(line=>`<div class="p-check">□ &nbsp; ${esc(line)}</div>`).join("")}
      <h2>One more question</h2><p>If the assistant had given the right answer with only D1, which test would still fail? R2 requires review when decisive evidence is missing. A correct guess could hide a retrieval defect.</p>`),
  ];
}
function printLessons(){
  const l=current();
  const pages=l?printLesson(l):inProject()?printProject():[...printStart(),...lessons.flatMap(printLesson),...printProject()];
  $("#printed").innerHTML=pages.map(({kicker,title,body,kind},i)=>`<article class="sheet ${kind}">
    <div class="page-head"><div>${logo} The Testing Academy</div><span>${esc(kicker)}</span></div>
    <div class="page-room"><div class="page-text"><h1>${esc(title)}</h1>${body}</div></div>
    <div class="page-foot"><span>AI Tester Blueprint 3.x &nbsp; / &nbsp; Tutorial</span><b>${i+1} &nbsp; / &nbsp; ${pages.length}</b></div>
  </article>`).join("");
  document.body.classList.add("sizing");
  for(const room of all(".page-room")){
    const body=room.firstElementChild;
    for(let j=0;j<22;j++){
      body.style.fontSize=(15.4-j*.16)+"px";
      body.style.setProperty("--air",(1.1-j*.027).toFixed(3));
      if(body.offsetHeight<=room.clientHeight-2)break;
    }
  }
  document.body.classList.remove("sizing");
}
