// The lab checklist is self-assessed. Quiz scores stay separate.
const inProject=()=>location.hash==="#project";
const marked=(l,i)=>!!record(l.id).lab?.[i];
const countDone=l=>l.lab.steps.filter((_,i)=>marked(l,i)).length;
const checked=value=>value?"checked":"";
const jump=(id,title)=>`<button data-jump="${id}">${esc(title)}</button>`;
const fold=(title,body)=>`<details class="fold"><summary>${esc(title)}</summary><div>${body}</div></details>`;
const explain=(entries)=>`<dl class="terms">${entries.map(([word,meaning])=>`<div><dt>${esc(word)}</dt><dd>${esc(meaning)}</dd></div>`).join("")}</dl>`;
const textInput=(id,label,hint)=>`<label class="draft" for="${id}">${esc(label)}</label>
  <textarea id="${id}" autocomplete="off" maxlength="10000" rows="4" placeholder="${esc(hint)}"></textarea>`;

function studyGuide(){
  return `<div class="open-book">
    ${fold("How to use this tutorial",`<div class="path">
      <div><b>Learn the idea</b><p>Trace the drawing one step at a time. Read the definitions and point out the input, the decision and the evidence in the example.</p></div>
      <div><b>Complete the lab</b><p>Predict each result before revealing the check. Mark a step only after comparing your work. Use Troubleshooting if the observation differs.</p></div>
      <div><b>Show what you learned</b><p>Answer the quiz and write a solution to the new case. Save notes exports your answers and checklist. The final project asks you to defend a release decision.</p></div>
    </div><p class="note">Practice with the supplied examples offline. For the live projects, open the linked source and follow its own setup guide. Use training data and keep keys, private documents and personal details out of notes and screenshots.</p>`)}
    ${fold("Teaching plan for a 45-minute class",`<ol>
      <li><b>5 minutes</b> · Ask students to predict the result of the opening example. Collect two different answers.</li>
      <li><b>10 minutes</b> · Use Focus to enlarge the drawing. Walk through the first two steps. Explain the evidence a tester would keep.</li>
      <li><b>15 minutes</b> · In pairs, students finish steps three and four. One operates the lab while the other checks the evidence, then they swap.</li>
      <li><b>10 minutes</b> · Introduce a fault from Troubleshooting. Ask which single comparison would isolate it. Use the chapter’s teaching prompt.</li>
      <li><b>5 minutes</b> · Collect the challenge response before revealing the solution. Save the notes for the next class.</li>
    </ol>`)}
    ${fold("Find a term in the course glossary",`<div class="gloss-list">${lessons.map(l=>`<div><a href="${go(l.id)}">${name(l.id)} · ${esc(l.title)}</a>${explain(l.terms)}</div>`).join("")}</div>`)}
  </div>`;
}
function jumpBar(l){
  return `<div class="jump" role="navigation" aria-label="In this chapter">
   ${jump("concept","Concepts")}${jump("walk","Guided lab")}${jump("diagnose","Troubleshooting")}
   ${jump("check","Quiz")}${jump("challenge","Challenge")}${jump("source","Files")}
  </div>`;
}
function foundation(l){
  return `<section id="concept" class="theory" tabindex="-1">
    <div class="goal row">${doodle("flag",40)}<div><b>What you’ll build</b><p>${esc(l.lab.outcome)}</p></div></div>
    <h2 class="section-title">How it works</h2><p>${esc(l.lab.why)}</p>
    ${explain(l.terms)}
  </section>`;
}
function labSteps(l){
  return `<section class="walk" id="walk" tabindex="-1">
    <div class="row between"><h2>Guided lab</h2><b class="stamp" id="lab-count" aria-live="polite">${countDone(l)} of 4 checked</b></div>
    <h3>Before you start</h3><p>${esc(l.lab.setup)}</p>
    <div class="actions"><button class="btn lab-download">${icon("notes")} Download lab files</button>
      <small>Extract Blueprint-labs.zip and open folder ${num(l.id)} for this worksheet.</small></div>
    <div class="stops" aria-label="Go to a lab step">${l.lab.steps.map(([title],i)=>`<button data-jump="step-${i}" data-done="${marked(l,i)}"><span>${num(i+1)}</span>${esc(title)}</button>`).join("")}</div>
    ${l.lab.steps.map(([title,body,example,expected],i)=>`<section class="stage" tabindex="-1" id="step-${i}">
      <div class="row"><span class="step-no">${num(i+1)}</span><h3>${esc(title)}</h3></div>
      <p>${esc(body)}</p>
      <div class="paper"><div class="row between bar"><strong>Step ${i+1} · Worked example</strong>
        <button class="btn" data-copy="${i}" aria-label="Copy step ${i+1}">${icon("copy")} Copy</button></div>
        <pre><code>${esc(example)}</code></pre></div>
      <details class="fold result"><summary>Check the result</summary><div><p>${esc(expected)}</p></div></details>
      <div class="row between step-foot">
        <label><input type="checkbox" data-done="${i}" ${checked(marked(l,i))}> I checked this step</label>
        <button data-jump="${i===3?'diagnose':'step-'+(i+1)}">${i===3?'Troubleshooting':'Next step'} ${icon("next")}</button>
      </div>
    </section>`).join("")}
  </section>`;
}
function diagnostics(l){
  return `<section class="diagnose" id="diagnose" tabindex="-1"><h2>Troubleshooting</h2>
    <p>Choose the symptom you observed.</p>
    ${l.lab.trouble.map(([symptom,fix])=>fold(symptom,`<p>${esc(fix)}</p>`)).join("")}
    </section>`;
}
function challenge(l){
  return `<section class="challenge" id="challenge" tabindex="-1">
    <div class="eyebrow">Independent practice</div><h2>Try a new case</h2>
    <p>${esc(l.lab.challenge)}</p>
    ${textInput("draft","Your solution","Write the expected result, the evidence and your reasoning.")}
    ${fold("Compare with the worked solution",`<p>${esc(l.lab.solution)}</p>`)}
    ${fold("Teaching prompt",`<p>${esc(l.lab.teacher)}</p>`)}
    </section>`;
}
function bindLab(l){
  const r=record(l.id);
  $("#draft").value=r.draft||"";
  $("#draft").oninput=e=>{r.draft=e.target.value;save()};
  all("input[data-done]").forEach(el=>el.onchange=()=>{
    (r.lab??={})[el.dataset.done]=el.checked;
    $('.stops button[data-jump="step-'+el.dataset.done+'"]').dataset.done=String(el.checked);
    $("#lab-count").textContent=countDone(l)+" of 4 checked";
    save();
  });
}
async function copySnippet(button){
  const source=$("pre code",button.closest(".paper"));
  try{
    await navigator.clipboard.writeText(source.textContent);
    button.textContent="Copied";
  }catch{
    const r=document.createRange();r.selectNodeContents(source);
    const selection=getSelection();selection.removeAllRanges();selection.addRange(r);
    button.textContent="Use Ctrl/Cmd+C";
  }
  setTimeout(()=>button.innerHTML=icon("copy")+" Copy",1800);
}
function projectView(){
  return `<div class="hero">${plane}<span class="crumb">Final project · Independent lab</span>
    <h1 tabindex="-1">${esc(project.title)}</h1><p class="lead">${esc(project.lead)}</p></div>
    <section class="case-data"><h2 class="section-title">Evidence pack</h2>${explain(project.facts)}</section>
    <section class="walk"><h2>Your review</h2>
      ${project.work.map(([title,question],i)=>`<section class="stage">
        <div class="row"><span class="step-no">${num(i+1)}</span><h3>${esc(title)}</h3></div>
        <p>${esc(question)}</p>${textInput("project-"+i,"Your response","Quote the evidence ID and state your decision.")}
      </section>`).join("")}
    </section>
    <section class="challenge">
      <h2>Check your release review</h2>
      ${fold("Show the worked review",explain(project.key))}
      <h3>Self-assessment</h3>
      ${project.rubric.map((criterion,i)=>`<label class="rubric"><input type="checkbox" data-criterion="${i}" ${checked(record(20).marks?.[i])}>${esc(criterion)}</label>`).join("")}
      <p id="rating" role="status"></p><small id="status"></small>
      <div class="actions"><button class="btn primary" id="submit-notes">${icon("notes")} Export my review</button></div>
    </section>
    <footer class="row between"><a class="btn" href="${go(19)}">${icon("back")} Job Tracker</a><a class="btn" href="#home">Course overview ${icon("book")}</a></footer>`;
}
function bindProject(){
  const r=record(20);
  r.drafts??={};r.marks??={};
  const update=()=>{
    $("#rating").textContent=all(".rubric input:checked").length+" of 4 criteria met · self-assessed";
    save();
  };
  project.work.forEach((_,i)=>{
    const input=$("#project-"+i);
    input.value=r.drafts[i]||"";
    input.oninput=e=>{r.drafts[i]=e.target.value;save()};
  });
  all("[data-criterion]").forEach(el=>el.onchange=()=>{r.marks[el.dataset.criterion]=el.checked;update()});
  $("#submit-notes").onclick=exportNotes;update();
}
