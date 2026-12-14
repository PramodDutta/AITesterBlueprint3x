const $ = (s, r=document)=>r.querySelector(s);
const all = (s, r=document)=>Array.from(r.querySelectorAll(s));
const esc = text=>String(text).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;");
const num = id=>String(id).padStart(2,"0");
const icons = {
  menu:"M3 6h18M3 12h18M3 18h18", close:"M5 5l14 14M5 19 19 5",
  print:"M6 8V3h12v5M6 17H3V8h18v9h-3M6 14h12v7H6zM17 11h1",
  notes:"M12 3v12M6 9l6 6 6-6M4 16v5h16v-5",
  present:"M3 9V3h6M15 3h6v6M3 15v6h6M15 21h6v-6",
  next:"M4 12h16M13 5l7 7-7 7", back:"M20 12H4m7-7-7 7 7 7",
  book:"M12 6q-4-3-10-1v14q6-2 10 1 4-3 10-1V5q-6-2-10 1v14",
  out:"M8 16 20 4M11 4h9v9M5 5H3v16h16v-2", check:"M4 12l5 5L21 5",
  copy:"M8 8h13v13H8zM15 5V3H3v12h2", search:"M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15 15l6 6",
};
const icon = key=>`<svg aria-hidden="true" class="ico" viewBox="0 0 24 24"><path d="${icons[key]}"/></svg>`;
const external = (label,url)=>`<a href="${esc(url)}" target="_blank" rel="noopener noreferrer">${esc(label)} ${icon("out")}</a>`;
const go = n=>n ? "#chapter-"+num(n) : "#home";
const current = ()=>lessons.find(x=>location.hash===go(x.id));
const name = n=>n===19?"Bonus project":"Chapter "+num(n);
const keys = {1:"Foundations",3:"Agents & workflows",7:"Knowledge & tools",11:"Python & teams",14:"Evaluation",17:"Orchestration",19:"Apply your skills"};
const homeSteps = [
  ["note","Plan","Start with a rule","Chapters 01–06 turn a task into prompts, test plans, visual workflows and classroom explanations."],
  ["tool","Build","Connect the pieces","Chapters 07–13 combine retrieval, MCP, Python and CrewAI in a test pipeline."],
  ["check","Evaluate","Check the evidence","Chapters 14–18 grade model answers and use LangChain and LangGraph to coordinate real test work."],
];
const storage = "tta.blueprint3x.course.v1";
const embedded = $("#embedded").textContent.trim();
let progress = {}, saved = true, step = 0, pythonURL, pythonBytes;
try { progress = JSON.parse(localStorage.getItem(storage) || "{}") || {}; } catch { saved=false; }
const record = id=>progress[id] || (progress[id]={});
const solved = lesson=>record(lesson.id).choice===lesson.answer;
const nextLesson = ()=>lessons.find(l=>!solved(l));
const content = $("#reading");
function save(){
  try { localStorage.setItem(storage,JSON.stringify(progress)); } catch { saved=false; }
  const status = $("#status");
  if(status) status.textContent = saved ? "Saved in this browser. Export your notes before moving the file." : "Session only. Download your notes before closing.";
}
function download(url,file){
  const a=document.createElement("a");
  a.href=url; a.download=file;
  document.body.appendChild(a); a.click(); a.remove();
}
function exportNotes(){
  const text=lessons.map(l=>[
    name(l.id)+" · "+l.title, l.goal, solved(l)?"Check passed":"Check pending",
    l.practice, "", record(l.id).note||"(no notes)", "",l.folder
  ].join("\n")).join("\n\n-----------------------\n\n");
  const url=URL.createObjectURL(new Blob(["AI Tester Blueprint 3.x · Study notes\n\n",text],{type:"text/plain;charset=utf-8"}));
  download(url,"AI-Tester-Blueprint-3x-notes.txt");
  setTimeout(()=>URL.revokeObjectURL(url),5000);
}
function sidebar(reveal=false){
  const query=$("#find").value.trim().toLowerCase(), id=current()?.id||0;
  const matches=lessons.filter(l=>[name(l.id),l.title,l.goal,l.intro,l.practice,l.label,l.example,Object.keys(l.links).join(" "),l.steps.flat().join(" ")].join(" ").toLowerCase().includes(query));
  const count=lessons.slice(0,18).filter(solved).length;
  $("#progress").innerHTML=`${count} of 18 checks passed<progress aria-label="Chapter checks passed" value="${count}" max="18"></progress>`;
  const link=(n,label)=>`<a href="${go(n)}" ${n===id?'aria-current="page"':""}>${label}</a>`;
  $("#nav").innerHTML = link(0,icon("book")+"Course overview") + matches.map(l=>
    (!query&&keys[l.id]?`<div class="group">${keys[l.id]}</div>`:"") +
    link(l.id,`<span class="num">${l.id===19?"★":num(l.id)}</span>${esc(l.title)}${solved(l)?'<span hidden>Passed</span>'+icon("check"):""}`)
  ).join("")+(matches.length?"":'<p class="note">No matches. Try “test” or “RAG”.</p>');
  if(reveal) $("#nav [aria-current]")?.scrollIntoView({block:"nearest"});
}
function board(steps, title, print=false){
  const arrow='<svg class="arrow" aria-hidden="true" viewBox="0 0 80 40" fill="none" stroke="#292738" stroke-linecap="round" stroke-width="3.8"><path d="M5 23Q32 12 72 20M55 8l18 12-17 10"/></svg>';
  const nodes=steps.map(([mark,label],j)=>{
    const shape="M14 6 Q96 3 206 5 Q215 5 215 14 L214 111 Q215 121 205 122 Q117 120 15 123 Q6 123 6 113 L5 15 Q5 6 14 6Z";
    const tag=print?"div":"button";
    return `<${tag} class="node" data-step="${j}" aria-pressed="${j===0}">
      <svg class="box" aria-hidden="true" viewBox="0 0 220 128" preserveAspectRatio="none">
        <path d="${shape}" stroke="#9673f5" stroke-width="11" fill="none" class="glow"/>
        <path d="${shape}" fill="${["#ffe59a","#d6ccff","#bdeed6"][j]}" stroke="#282438" stroke-width="2.55"/>
        <path d="${shape}" fill="none" stroke="#282438" stroke-width="1" opacity=".54" transform="translate(1.4 -1) rotate(.4 110 64)"/>
      </svg>
      <svg class="mark" aria-hidden="true" viewBox="-26 -26 52 52">${drawMark(mark,0,0,46,-3)}</svg>
      <span>${esc(label)}</span>
    </${tag}>`;
  }).join(arrow);
  const flow=`<div class="flow">${nodes}</div>`;
  if(print) return flow;
  return `<section class="board">
    <div class="row between board-top"><h2 class="hand">${esc(title)}</h2>
    <button class="btn" id="nextstep">Step ${icon("next")}</button></div>
    ${flow}
    <div class="explainer">
      <div class="counter"></div><p aria-live="polite"></p>
      <div class="pager"><button aria-label="Previous step" id="prior">${icon("back")}</button><button aria-label="Next step" id="after">${icon("next")}</button></div>
    </div>
  </section>`;
}
function highlight(n){
  const steps=current()?.steps||homeSteps;
  step=(n+steps.length)%steps.length;
  all(".node",content).forEach((node,i)=>node.setAttribute("aria-pressed",String(i===step)));
  $(".counter",content).textContent = num(step+1)+" / 03";
  $(".explainer p",content).innerHTML = `<b>${esc(steps[step][2])}.</b> ${esc(steps[step][3])}`;
  $("#nextstep").innerHTML=(step===2?"Replay":"Step")+" "+icon("next");
}
function pyButtons(){
  return embedded ? `<button class="btn primary py-open">${icon("book")} Open Python book</button>
    <button class="btn py-save">${icon("notes")} Save Python HTML</button>` :
    '<a class="btn primary" href="chapter_11_Python_Learning/playbook/index.html">Open Python book</a>';
}
function pyBook(saveFile){
  if(!pythonURL){
    pythonBytes=Uint8Array.from(atob(embedded),ch=>ch.charCodeAt(0));
    pythonURL=URL.createObjectURL(new Blob([pythonBytes],{type:"text/html;charset=utf-8"}));
  }
  if(saveFile) return download(pythonURL,"Python-for-Testers.html");
  const frame=$("#python iframe");
  // A file:// parent cannot follow fragment links in a blob:null document in Chromium.
  // Use srcdoc for the viewer and a byte-for-byte Blob for the standalone download.
  if(!frame.hasAttribute("srcdoc")){
    frame.srcdoc=new TextDecoder().decode(pythonBytes).replace("<head>", '<head><base href="about:srcdoc">');
  }
  $("#python").showModal();
}
const underline='<svg aria-hidden="true" viewBox="0 0 300 15"><path d="M5 11Q150 -1 293 8" fill="none" stroke="#ffd863" stroke-width="8" stroke-linecap="round"/></svg>';
function home(){
  const next=nextLesson();
  return `<div class="hero">${plane}
    <span class="crumb">The Testing Academy · 3.x</span>
    <h1 tabindex="-1">AI Tester <span>Blueprint${underline}</span></h1>
    <p class="lead">Follow a QA task from the first prompt to a tested AI workflow. Explore 18 chapters, try the Python labs and test your skills on a working app.</p>
    <div class="actions">
      <a href="${go(next?.id||1)}" class="btn primary">${next?((next.id===1?"Start ":"Continue to ")+name(next.id).toLowerCase()):"Review chapter 01"} ${icon("next")}</a>
      <button class="btn" id="jump">${icon("book")} Browse chapters</button>
    </div>
  </div>
  ${board(homeSteps,"Your path through the course")}
  <div class="row between section-title"><h2 id="directory">Choose a chapter</h2><span class="stamp">18 + bonus</span></div>
  <p>Tap a drawing to trace each step. Try the worked example, answer one question and save a note. The lessons work offline. GitHub links open the original projects online.</p>
  <div class="grid">${lessons.map(l=>`<a class="tile" href="${go(l.id)}">${doodle(l.steps[0][0],40)}
    <div><span class="eyebrow">${name(l.id)}${solved(l)?" · Passed":""}</span><h3>${esc(l.title)}</h3><p>${esc(l.goal)}</p></div>${icon("next")}</a>`).join("")}</div>
  <section class="python"><h2>Python for testers</h2><p>Take the complete Chapter 11 book with you, from print() through pytest.</p><div class="actions">${pyButtons()}</div></section>
  <footer><p class="fine">Based on Pramod Dutta’s ${external("AI Tester Blueprint 3.x","https://github.com/PramodDutta/AITesterBlueprint3x")} · The Testing Academy</p></footer>`;
}
function simulation(id){
  if(id===15) return `<section class="sim"><h3>Try a score</h3><div class="row"><label for="score">Judge score</label>
    <input type="range" min="0" max="100" value="89" id="score" aria-valuetext="0.89"></div><output id="verdict" for="score"></output></section>`;
  if(id===18) return `<section class="sim"><h3>Run the retry simulator</h3>
    <div class="row"><select aria-label="Scripted test" id="case"><option>login_redirect</option><option>checkout_pay</option><option>cart_total</option></select>
    <button class="btn primary" id="attempt">Run one attempt</button><button class="btn" id="reset">Reset</button></div>
    <output id="trace" aria-live="polite">No attempts yet · maximum 3</output></section>`;
  return "";
}
function check(l,choice){
  if(choice!==undefined){
    record(l.id).choice=choice;
    save(); sidebar();
  }
  const pick=record(l.id).choice;
  all(".choice",content).forEach((b,j)=>{
    b.className="choice"+(pick===j?(solved(l)?" good":" bad"):"");
    b.setAttribute("aria-pressed",String(pick===j));
  });
  $(".feedback",content).innerHTML=pick==null?"":`<strong class="${solved(l)?"correct":"wrong"}">${solved(l)?"Correct.":"Try again."}</strong>${esc(l.why)}`;
}
function lessonView(l){
  const prev=lessons[l.id-2],next=lessons[l.id];
  return `<div class="hero">${plane}<span class="crumb">${name(l.id)}${l.id<19?" of 18":""}</span>
    <h1 tabindex="-1">${esc(l.title)}</h1><p class="lead">${esc(l.intro)}</p></div>
    ${l.id===11?`<div class="actions">${pyButtons()}</div>`:""}
    ${board(l.steps,l.goal)}
    <section class="paper"><div class="bar row between"><strong>${esc(l.label)}</strong>
      <button class="btn" id="copy">${icon("copy")} Copy</button></div><pre><code>${esc(l.example)}</code></pre></section>
    ${simulation(l.id)}
    <section class="try"><div class="eyebrow">Check your understanding</div><h3>${esc(l.question)}</h3>
      ${l.choices.map((c,j)=>`<button class="choice" data-choice="${j}"><span class="num">${"ABC"[j]}</span>${esc(c)}</button>`).join("")}
      <p class="feedback" aria-live="polite"></p></section>
    <section class="lab"><div class="eyebrow">Classroom practice</div><p>${esc(l.practice)}</p>
      ${l.notes.map(([title,detail,url])=>`<p class="note">${external(title,url)} · ${esc(detail)}</p>`).join("")}
    </section>
    <h2 class="section-title">Explore the source</h2>
    <p>Open the original material on GitHub. Live projects can require installation, accounts or paid model calls.</p>
    <div class="source">${external("Project folder",l.folder)}${Object.entries(l.links).map(([k,v])=>external(k,v)).join("")}</div>
    <section class="notebook"><h3><label for="memo">My notes</label></h3>
      <textarea id="memo" maxlength="10000" placeholder="What did you observe? What would you check next?"></textarea>
      <small id="status"></small></section>
    <footer><div class="row between"><a class="btn" href="${go(l.id-1)}">${icon("back")} ${prev?esc(prev.title):"Overview"}</a>
    <a class="btn primary" href="${go(next?.id)}">${next?esc(next.title):"Back to overview"} ${icon("next")}</a></div></footer>`;
}
function interactions(l){
  check(l);
  $("#memo").value=record(l.id).note||"";
  save();
  $("#memo").oninput=e=>{record(l.id).note=e.target.value;save()};
  $("#copy").onclick=async e=>{
    const b=e.currentTarget;
    try { await navigator.clipboard.writeText(l.example); b.textContent="Copied"; }
    catch {
      const r=document.createRange(); r.selectNodeContents($("pre code"));
      const s=window.getSelection(); s.removeAllRanges(); s.addRange(r);
      b.textContent="Use Ctrl/Cmd+C";
    }
    setTimeout(()=>b.innerHTML=icon("copy")+" Copy",2500);
  };
  if(l.id===15){
    const score=$("#score");
    score.oninput=()=>{
      const n=Number(score.value),v=(n/100).toFixed(2);
      score.setAttribute("aria-valuetext",v);
      $("#verdict").textContent=v+(n>=90?" ≥ 0.90 · PASS":" < 0.90 · FAIL");
    };
    score.oninput();
  }
  if(l.id===18){
    const runs=[["failed","failed","passed"],["failed","failed","failed"],["passed"]];
    let history=[];
    $("#case").onchange=$("#reset").onclick=()=>{
      history=[]; $("#attempt").disabled=false;
      $("#trace").textContent="No attempts yet · maximum 3";
    };
    $("#attempt").onclick=()=>{
      const outcome=runs[$("#case").selectedIndex][history.length];
      history.push(outcome);
      const stop=outcome==="passed"||history.length===3;
      $("#attempt").disabled=stop;
      const verdict=!stop?"retry":outcome==="failed"?"persistent failure":history.length>1?"passed on retry · investigate":"stable pass";
      $("#trace").textContent=history.join(" → ")+" · "+verdict;
    };
  }
}
function drawer(on){
  document.body.classList.toggle("open",on);
  $("#menu").setAttribute("aria-expanded",String(on));
  if(on){$("#find").focus();sidebar(true)}
}
function render(){
  drawer(false);
  const l=current();
  document.title=`${l?l.title+" · ":""}AI Tester Blueprint 3.x`;
  const printLabel=l?"Print lesson":"Print course";
  $("#print span").textContent=printLabel;
  $("#print").setAttribute("aria-label",printLabel+" or save as PDF");
  content.innerHTML=l?lessonView(l):home();
  highlight(0); sidebar(true);
  if(l) interactions(l);
  else $("#jump").onclick=()=>$("#directory").scrollIntoView();
  content.onclick=e=>{
    const b=e.target.closest("button");
    if(!b) return;
    if("step" in b.dataset) highlight(Number(b.dataset.step));
    if(["nextstep","after"].includes(b.id)) highlight(step+1);
    if(b.id==="prior") highlight(step-1);
    if("choice" in b.dataset) check(l,Number(b.dataset.choice));
    if(b.matches(".py-open,.py-save")) pyBook(b.matches(".py-save"));
  };
  window.scrollTo(0,0);
  $("h1",content).focus({preventScroll:true});
}
function printLessons(){
  const l=current();
  $("#printed").innerHTML=(l?[l]:lessons).map(x=>`<article>
    <div class="eyebrow">AI Tester Blueprint 3.x · ${name(x.id)}</div>
    <h1>${esc(x.title)}</h1><p>${esc(x.intro)}</p>${board(x.steps,x.goal,true)}
    ${x.steps.map(([,label,,detail])=>`<p><b>${esc(label)}.</b> ${esc(detail)}</p>`).join("")}
    <h2>${esc(x.label)}</h2><pre>${esc(x.example)}</pre>
    <h2>Check your understanding</h2><p>${esc(x.question)}</p>
    <p><b>${esc(x.choices[x.answer])}.</b> ${esc(x.why)}</p>
    <h2>Classroom practice</h2><p>${esc(x.practice)}</p>
    ${external("Source material on GitHub",x.folder)}
  </article>`).join("");
}
window.addEventListener("beforeprint",printLessons);
window.addEventListener("afterprint",()=>$("#printed").replaceChildren());
window.addEventListener("hashchange",()=>{if(location.hash!=="#reading")render()});
$(".skip").onclick=e=>{e.preventDefault();content.focus()};
$("#brand").insertAdjacentHTML("afterbegin",logo);
for(const id of ["menu","close","glass"]) $("#"+id).innerHTML=icon(id==="glass"?"search":id);
for(const [id,label] of Object.entries({notes:"Save notes",print:"Print",present:"Focus"})){
  $("#"+id).innerHTML=icon(id)+`<span>${label}</span>`;
}
$("#menu").onclick=()=>drawer(true);
$("#shade").onclick=$("#close").onclick=()=>{drawer(false);$("#menu").focus()};
$("#nav").onclick=e=>{if(e.target.closest("a")){drawer(false);$("#find").value="";setTimeout(()=>sidebar(true),0)}};
$("#find").oninput=()=>sidebar();
$("#present").onclick=()=>{
  const on=document.body.classList.toggle("focus");
  $("#present").setAttribute("aria-pressed",String(on));
  $("#present span").textContent=on?"Show chapters":"Focus";
  if(!on) sidebar(true);
};
$("#notes").onclick=exportNotes;
$("#print").onclick=()=>window.print();
$("#exitpy").onclick=()=>$("#python").close();
document.addEventListener("keydown",e=>{
  if(e.key==="Escape"&&!$("#python").open){
    if(document.body.classList.contains("open")) $("#close").click();
    else if(document.body.classList.contains("focus")) $("#present").click();
  }
});
render();
