const $ = (s, root=document)=>root.querySelector(s);
const $$ = (s, root=document)=>Array.from(root.querySelectorAll(s));
const esc = v=>String(v).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const number = i=>String(i).padStart(2,"0");
const icons={
 menu:'<path d="M3 5h18M3 12h18M3 19h18"/>',
 book:'<path d="M12 6q-4-3-10-1v14q6-2 10 1 4-3 10-1V5q-6-2-10 1v14"/>',
 down:'<path d="M6 9l6 6 6-6"/>',
 next:'<path d="M4 12h16M13 5l7 7-7 7"/>',
 back:'<path d="M20 12H4m7-7-7 7 7 7"/>',
 step:'<path d="M3 6l10 6-10 6zM17 5v14"/>',
 play:'<path d="M5 4.7Q5 3 6.5 4l13 7q1.6 1 0 2l-13 7Q5 21 5 19.3Z" fill="currentColor" stroke-width="1.1"/>',
 pause:'<path d="M8 5v14m8-14v14" stroke-width="4"/>',
 reset:'<path d="M3 4v6h6M3.3 10a9 9 0 1 1 1 7"/>',
 download:'<path d="M12 3v12m-5-5 5 5 5-5M3 15v4q0 2 2 2h14q2 0 2-2v-4"/>',
 terminal:'<rect x="2" y="4" width="20" height="16" rx="3"/><path d="M6 8l4 4-4 4m7-1h4"/>',
 present:'<path d="M2 4h20M4 4v12h16V4m-8 12v3l-4 3m4-3 4 3"/>',
 print:'<path d="M6 8V3h12v5M6 17H3q-1 0-1-2v-5q0-2 2-2h16q2 0 2 2v5q0 2-2 2h-2M6 14h12v7H6zM18 11h1"/>',
 ref:'<path d="M4 19V5q0-2 3-2h12v18H7q-3 0-3-2t3-2h12M8 8h7M8 12h5"/>',
 expand:'<path d="M3 9V3h6m6 0h6v6M3 15v6h6m6 0h6v-6"/>',
 close:'<path d="M5 5l14 14M19 5 5 19"/>',
 copy:'<rect x="8" y="8" width="13" height="13" rx="2.5"/><path d="M15 5V4q0-2-2-2H5Q2 2 2 5v8q0 2 3 2h.1"/>',
 source:'<path d="M7 6l-5 6 5 6m10-12 5 6-5 6m-3-15-4 18"/>',
 external:'<path d="M14 4h6v6m0-6-9 9M9 5H5q-2 0-2 2v12q0 2 2 2h12q2 0 2-2v-5"/>',
 picture:'<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8.5" cy="8" r="1.5"/><path d="M3 18l5-5 4 4 5-6 4 4"/>',
 ok:'<path d="M4 12l5 5L20 6"/>',
 screens:'<path d="M4 18V4h16v14zM8 21h8M12 18v3"/>'
};
const ico=k=>`<svg class="icon" aria-hidden="true" viewBox="0 0 24 24">${icons[k]}</svg>`;
const btn=(action,icon,label,cls="btn",title=label)=>`<button type="button" class="${cls}" data-action="${action}" title="${esc(title)}" aria-label="${esc(title)}">${icon?ico(icon):""}${esc(label)}</button>`;
const thin=(action,icon,label)=>btn(action,icon,"","icon-btn",label);
const lessonNum=()=>Math.max(0,lessons.findIndex(l=>l.id===location.hash.slice(1)));
let idx=lessonNum(),demo=0,pos=-1,steps=[],timer=0,reply='',mode=0,expanded=false;
const board = ()=>$(".paper");
const nav=()=>lessons.map((l,i)=>{
 let group=({1:'Foundations',6:'Memory & agents',10:'Projects'})[i];
 return (group?`<div class="rail-label">${group}</div>`:'')+`<a href="#${l.id}" data-lesson="${i}"><span class="num">${i?number(i):ico("book")}</span><span>${esc(l.menu)}</span></a>`;
}).join('');
function shell(){
 $('#regular').innerHTML=`<div class="row">${thin("drawer","menu","Open workshop menu")}<a href="#overview" class="brand" data-lesson="0">${logo}AI Tester Blueprint<span class="chapter">LangGraph workshop</span></a></div><div class="tools">${btn("setup","terminal","Python setup","btn plain setup")}${btn("zip","download","Download code","btn zip","Download code")}${btn("present","present","Present","btn primary","Present")}</div>`;
 $('#drawer-toggle')?.removeAttribute('hidden');
 $('[data-action="drawer"]').id='drawer-toggle';
 $('#drawer-toggle').setAttribute("aria-controls","rail");
 $('#drawer-toggle').setAttribute("aria-expanded","false");
 $('#rail').innerHTML=`<div class="rail-title">Workshop<span>12 demos</span></div><nav class="topics" aria-label="Lessons">${nav()}</nav><div class="ref-actions">${btn("reference","ref","Quick reference","ref-btn")}${btn("print","print","Print lesson","ref-btn")}</div>`;
 $('#scrim').dataset.action="drawer";
}
function presentNav(){
 $('.present-bar').innerHTML=`<div class="row">${thin("prev","back","Previous lesson")}<span class="count">${idx?'Lesson '+number(idx)+' / 11':'Overview'}</span>${thin("next","next","Next lesson")}</div><div class="row"><span class="footnote hint" style="margin:0">← → lessons &nbsp; · &nbsp; Space to step</span>${btn("jump-code","source","Code","btn")}${btn("present","close","Exit","btn primary","Exit presentation")}</div>`;
 $('.present-bar [data-action="prev"]').disabled=idx===0;
 $('.present-bar [data-action="next"]').disabled=idx===11;
}
const rule=`<svg class="under" aria-hidden="true" preserveAspectRatio="none" viewBox="0 0 290 16"><path d="M3 12Q133 -1 286 8Q205 5 165 12Q239 4 285 10" fill="none" stroke="#b49afa" stroke-width="3" stroke-linecap="round"/><path d="M23 15Q135 4 256 11" fill="none" stroke="#ccbaff" stroke-width="1.7" stroke-linecap="round"/></svg>`;
function paper(l){
 return `<figure class="paper" aria-label="${esc(l.board)}. Simulated walkthrough."><div class="dots"><div class="paper-head">
 <div class="paper-name">${doodle("pencil",26,-4)}${esc(l.board)}</div>
 <div class="one-line">${scenarios[idx].length?`<label class="scenario"><span class="sr">Choose a scenario</span><select aria-label="Choose a scenario" id="scenario">${scenarios[idx].map((name,j)=>`<option value="${j}">${esc(name)}</option>`).join('')}</select>${ico('down')}</label>`:''}${thin("expand","expand","Enlarge diagram")}</div></div>
 ${sketch(idx)}${sketch(idx,true)}
 </div>
 <figcaption class="paper-bottom"><div class="demo-nav">${btn("play","play","Play demo","btn primary")}${btn("step","step","Step","btn","Step")}${btn("reset","reset","","icon-btn plain","Reset demo")}</div>
 <div class="caption" role="status" aria-live="polite"></div><div class="demo-choices" hidden>${btn("yes","","Approve","btn primary")}${btn("no","","Decline")}</div></figcaption>
 </figure>`;
}
function highlight(s) {
 const split=/(#[^\n]*|(?:f|r)?'(?:[^'\\\n]|\\.)*'|(?:f|r)?"(?:[^"\\\n]|\\.)*"|\b(?:def|return|for|from|import|in|if|elif|else|class|while|try|except|with|as|is|not|and|or|True|False|None|async|await|raise|break|continue|pass)\b|[a-zA-Z_]\w*(?=\())/g;
 return s.split(split).map((x,j)=>{
   if(!(j%2)) return esc(x);
   const kind=x.startsWith("#")?"com":/^(?:f|r)?["']/.test(x)?"str":/^(def|return|for|from|import|in|if|elif|else|class|while|try|except|with|as|is|not|and|or|True|False|None|async|await|raise|break|continue|pass)$/.test(x)?"kw":"fn";
   return `<span class="${kind}">${esc(x)}</span>`;
 }).join('');
}
const snippet=x=>`<pre class="snippet" tabindex="0"><code>${highlight(x)}</code></pre>`;
function lessonBody(l){
 let blocks=`<section class="blocks"><h2>${l.section}</h2><div class="grid">${l.points.map(([key,t,d,e],i)=>`<div class="building"><h3>${doodle(key,42,[-7,4,-4][i])}${esc(t)}</h3><p>${esc(d)}</p><code>${esc(e)}</code></div>`).join('')}</div>
 <p class="story">${esc(l.story)}</p></section>`;
 let theory=l.build?`<section class="recipe"><h2>${idx?'Build it line by line':'How do you build a graph?'}</h2><ol class="recipe-list">${l.build.map(([t,d,c])=>`<li><h3>${esc(t)}</h3><p>${esc(d)}</p>${snippet(c)}</li>`).join('')}</ol></section>`:`<section class="focus"><h2>${esc(l.focus)}</h2><p>${esc(l.explain)}</p>${snippet(l.key)}</section>`;
 let compare=idx?"":`<details class="compare"><summary>${ico("book")}How does this fit with LangFlow and LangChain?${ico("down")}</summary><div class="detail-body"><ul><li><b>LangFlow, Chapter 5.</b> You connect components on a visual canvas.</li><li><b>LangChain, Chapter 17.</b> A helper such as <code>create_agent</code> sets up a standard model and tool loop. It uses LangGraph underneath.</li><li><b>LangGraph, Chapter 18.</b> You choose the steps, data and arrows yourself. Use it when a specific review, retry or approval must happen.</li></ul><p>For a small calculation in a fixed order, a plain Python function may be all you need.</p></div></details>`;
 return blocks+theory+`<div class="line">${doodle("bulb",38)}<p>${esc(l.line)}</p></div>`+compare+
 `<section id="code"><div class="section-row"><h2>${idx?'Run the Python example':'The complete login example'}</h2>${btn("setup","terminal","Python setup","text-btn")}</div>
 <div id="listing"></div>
 </section>
 <section class="talk"><h2>Ask the class</h2><p class="question">${esc(l.q)}</p><details><summary>Reveal answer${ico("down")}</summary><div class="detail-body">${esc(l.a)}</div></details><h3>Try it yourself</h3><p>${esc(l.try)}</p></section>
 <div class="bottom-links"><span>LangGraph workshop · Walkthrough ${idx+1} of 12</span>${btn("zip","download","All 12 Python files","text-btn")}</div>
 <div class="book-nav">${idx?`<a class="btn" href="#${lessons[idx-1].id}" data-lesson="${idx-1}">${ico('back')} Previous</a>`:btn("reference","ref","Quick reference","text-btn")}
 ${idx<11?`<a class="btn primary" href="#${lessons[idx+1].id}" data-lesson="${idx+1}">${idx?"Next":"Start lesson 01"} · ${esc(lessons[idx+1].menu)} ${ico("next")}</a>`:`<a class="btn primary" href="#overview" data-lesson="0">${ico("book")} Back to overview</a>`}</div>`;
}
function listing(){
 const f=files[idx];
 $("#listing").innerHTML=`<div class="run-how"><p>In the extracted code folder, run this after Python setup.</p><code>python classroom/${esc(f.name)}</code></div>
 <div class="codebox"><div class="codebar"><div class="one-line">${ico("source")}${esc(f.name)}</div><div class="file-actions">${btn("copy","copy","Copy","btn","Copy Python")}${btn("save","download",".py","btn","Download Python file")}</div></div>
 <pre tabindex="0" aria-label="Python code"><code>${highlight(f.code)}</code></pre></div>
 <div class="out"><div class="micro">${ico("terminal")}Saved output</div><pre>${esc(f.output)}</pre></div>
 <p class="footnote">Recorded on Python 3.12. The interactive diagram uses sample data. Changing a scenario leaves the downloaded program unchanged.</p>`;
}
function render(){
 clearTimer();idx=lessonNum();demo=0;pos=-1;reply="";expanded=false;
 const l=lessons[idx];
 document.title=idx ? l.title+" · LangGraph workshop" : "LangGraph workshop · 12 Python walkthroughs";
 const title=esc(l.title).replace(l.accent,`<span class="accent">${l.accent}${rule}</span>`);
 const tag=idx?`Lesson ${number(idx)} <i></i> ${l.tag}`:l.tag;
 $("#lesson").innerHTML=`<article class="${idx?"lesson-page":"overview"}"><div class="intro"><div class="eyebrow">${tag}</div><h1 tabindex="-1">${title}</h1><p class="lead">${esc(l.lead)}</p>${idx?'':plane}</div>${paper(l)}${lessonBody(l)}</article>`;
 for(const a of $$('.topics a')){if(Number(a.dataset.lesson)===idx)a.setAttribute("aria-current","page");else a.removeAttribute("aria-current")}
 presentNav();listing();reset();
 if($("#scenario")) $("#scenario").onchange=e=>{demo=Number(e.target.value);reset()};
 closeDrawer();
 window.scrollTo(0,0);
 if(railVisible()){
   const a=$('.topics [aria-current]'),rail=$("#rail");
   if(a.offsetTop+a.offsetHeight>=rail.clientHeight+rail.scrollTop)rail.scrollTop=a.offsetTop-rail.clientHeight+80;
   if(a.offsetTop<rail.scrollTop)rail.scrollTop=a.offsetTop-40;
 }
}
function railVisible(){return innerWidth>970&&!mode}
function closeDrawer(){
 document.body.classList.remove('drawer-open');$('#drawer-toggle').setAttribute('aria-expanded','false');
}
function clearTimer(){window.clearTimeout(timer);timer=0}
function reset(){
 clearTimer();steps=stepsFor(idx,demo);pos=-1;reply="";
 for(const t of $$(".liveText text")){if(!t.dataset.raw)t.dataset.raw=t.textContent;t.textContent=t.dataset.raw}
 update();
}
const waiting=()=>steps[pos]?.[3]==="ask"&&!reply;
function update(){
 const now=steps[pos],last=pos===steps.length-1,wait=waiting();
 const active=(now?.[0]||"").split(" ");
 const done=new Set(steps.slice(0,Math.max(0,pos)).flatMap(s=>s[0].split(' ')));
 $$(".step[data-part]").forEach(el=>{
  const id=el.dataset.part;
  el.classList.toggle("done",done.has(id)&&!active.includes(id));
  el.classList.toggle("active",active.includes(id));
 });
 $$(".wire").forEach(w=>{
  const {from,to}=w.dataset;let used=false,hot=false;
  for(let j=1;j<=pos;j++){
    const hit=steps[j-1][0].split(' ').includes(from)&&steps[j][0].split(' ').includes(to);
    if(hit){used=true;hot=j===pos}
  }
  w.classList.toggle("used",used);w.classList.toggle("hot",hot);
 });
 if(now?.[2])for(const t of $$(".liveText text"))t.textContent=now[2];
 if(idx===6) {
  const nightly=pos<0?3:Math.min(pos,3),smoke=pos<0||pos>3?1:0;
  for(const el of $$('[data-part="nightly"] text'))el.textContent="Nightly · "+nightly+(nightly===1?" run":" runs");
  for(const el of $$('[data-part="smoke"] text'))el.textContent="Smoke · "+smoke+(smoke===1?" run":" runs");
 }
 let msg=now?now[1]:lessons[idx].hint;
 if(reply&&idx===7&&now[0]==="question")msg=reply==="yes"?"Approved. Follow the Yes branch.":"Declined. Follow the No branch.";
 if(reply&&idx===10&&now[0]==="notes") msg=(reply==="yes"?"Approved. ":"Declined. ")+msg;
 $('.caption').innerHTML=(pos<0?"":`<strong>${pos+1} / ${steps.length}</strong>`)+`<span>${esc(msg)}</span>`;
 $('.demo-choices').hidden=!wait;
 const play=$('[data-action="play"]'),label=timer?"Pause":last?"Replay":pos>=0?"Continue":"Play demo";
 play.innerHTML=ico(timer?'pause':last?'reset':'play')+label;
 play.setAttribute('aria-label',label);play.title=label;
 play.disabled=wait;$('[data-action="step"]').disabled=wait||last;
}
function advance(auto=false){
 clearTimer();
 if(waiting()||pos>=steps.length-1){update();return}
 pos++;
 if(auto&&!waiting()&&pos<steps.length-1)timer=setTimeout(()=>advance(true),2350);
 update();
}
function play(){
 if(timer){clearTimer();update();return}
 if(pos===steps.length-1)reset();
 advance(true);
}
function answer(choice){
 if(!waiting())return;
 reply=choice;
 if(idx===7&&reply==='no')steps[pos+2]=['no','Leave both tests in the main suite.'];
 advance(true);$('[data-action="play"]').focus({preventScroll:true});
}
function modal(title,body){
 clearTimer();update();
 let d=$("#modal");d.innerHTML=`<div class="section-row"><h2 id="dialog-title">${title}</h2>${thin("close","close","Close dialog")}</div>${body}`;
 if(!d.open)d.showModal();d.scrollTop=0;
}
function setup(win=false){
 const cmd=(win?"py -3.12 -m venv .venv\n.venv\\Scripts\\activate.bat":"python3 -m venv .venv\nsource .venv/bin/activate")+"\npython -m pip install -r requirements.txt\npython classroom/01_hello.py";
 modal("Set up Python",`<p>The diagrams work offline in this page. To run or edit the Python, download the code, unzip it and open a terminal inside <code>LangGraph-Chapter-18-Code</code>.</p>
 <h3>1. Prepare the classroom examples</h3><p>Use Python 3.12 and an internet connection for the package install. All 12 classroom files work without API keys.</p>
 <div class="code-tabs"><button data-action="mac" aria-pressed="${!win}">macOS / Linux</button><button data-action="win" aria-pressed="${win}">Windows · Command Prompt</button></div>
 ${snippet(cmd)}
 <h3>2. Run a lesson</h3><p>The last command runs lesson 01. You should see “Hello Pramod, your first graph ran.” Change the filename for any other lesson. If you saved just a .py file, run it from its own folder after installing <code>langgraph==1.2.12</code> and <code>langchain-core==1.6.5</code>.</p>
 <h3>3. Check your result</h3>
 <p>Compare the terminal with the matching file in <code>outputs</code>. Lessons 08 and 09 use scripted model replies. Lesson 09 calls a real local Python tool. Lesson 11 simulates a cart check and replaces <code>class-report.html</code> in your working directory each time.</p>
 ${btn("zip","download","Download code","btn primary")}`);
}
function reference(){
 let terms=[
 ["Graph","The steps and the rules that connect them."],["State","The shared fields a graph reads and updates."],["Node","A function that does one job and returns an update."],["Edge","A connection from one step to the next."],["Router","A function that picks the next destination from the state."],["Reducer","A rule that combines updates for one field."],["Checkpoint","A saved snapshot of the run, associated with a thread ID."],["Interrupt","A pause that lets the caller provide an answer."],["Agent","A model-driven loop that can request tools to solve a task."],["Flaky test","A test that passes and fails under equivalent conditions."],["CI","Continuous integration. A service runs checks as the code changes."]];
 modal("Quick reference",`<p>Use the drawing as a map. Read the labels and follow the arrows from START to END.</p><div class="key">${[["job","Work step"],["fork","Decision"],["memory","Data / checkpoint"],["human","Human pause"],["model","Model step"]].map(([k,t])=>`<span><i class="swatch" style="background:${palette[k]}"></i>${t}</span>`).join('')}</div><p>Green and red also distinguish successful and failed outcomes. Thin handwritten arrows are notes. Dotted lines show saved data.</p>
 <dl class="defs">${terms.map(([k,v])=>`<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl>
 <h3>Teach from the diagram</h3><p>Choose a scenario and press <b>Step</b> for one action or <b>Play demo</b> for the whole path. The diagrams use sample data. They never run Python or contact external services.</p><p>In <b>Present</b> mode, use the left and right arrow keys for lessons, Space to step and Esc to exit. Print lesson uses the selected example and includes the answer.</p>
 <h3>What to check if a run stops</h3><ul><li><code>ModuleNotFoundError</code> · Activate the environment used during setup.</li><li><code>InvalidUpdateError</code> · Check for multiple writers to a field without a reducer.</li><li><code>GraphRecursionError</code> · Check the loop’s stop condition before increasing the step limit.</li><li>Resume failed · Reuse the same checkpointer and thread ID.</li></ul>`)
}
function download(payload,filename,type) {
 const a=document.createElement('a');
 const url=URL.createObjectURL(new Blob([payload],{type}));
 a.href=url;a.download=filename;document.body.append(a);a.click();a.remove();
 setTimeout(()=>URL.revokeObjectURL(url),30000);
}
async function copyCode(b){
 let copied=false;
 try{await navigator.clipboard.writeText(files[idx].code);copied=true}catch{
  const r=document.createRange();r.selectNodeContents($('.codebox code'));const s=getSelection();s.removeAllRanges();s.addRange(r);
  try{copied=document.execCommand('copy')}catch{}
  if(copied)s.removeAllRanges();
 }
 b.innerHTML=ico(copied?'ok':'copy')+(copied?'Copied':'Select & copy');
 if(!copied){const msg=$('#notice');msg.textContent='Text selected. Press Ctrl+C or ⌘C to copy.';msg.hidden=false;setTimeout(()=>msg.hidden=true,3500)}
 setTimeout(()=>{if(b.isConnected)b.innerHTML=ico('copy')+'Copy'},2200);
}
function expand(){
 expanded=!expanded;board().classList.toggle('is-expanded',expanded);
 let el=$('[data-action="expand"]');el.innerHTML=ico(expanded?"close":"expand");
 el.title=expanded?'Close enlarged diagram':'Enlarge diagram';el.setAttribute('aria-label',el.title);
 for(const t of $$("header,.present-bar,aside, article > :not(.paper),.skip")) t.inert=expanded;
 el.focus({preventScroll:true});
}
function present(){
 if(expanded)expand();
 mode=!mode;document.body.classList.toggle("presenting",mode);closeDrawer();window.scrollTo(0,0);$('h1').focus({preventScroll:true});
}
function navigate(j){
 if(j<0||j>11)return;
 if(expanded)expand();
 if(idx!==j)location.hash=lessons[j].id;
 else{closeDrawer();window.scrollTo(0,0)}
}
function toggleDrawer(){
 const isOpen=document.body.classList.toggle("drawer-open");$('#drawer-toggle').setAttribute('aria-expanded',isOpen);
 if(isOpen)$('.topics a[aria-current]').focus();
}
document.addEventListener("click",e=>{
 const a=e.target.closest('[data-lesson]');if(a&&!(e.ctrlKey||e.metaKey||e.shiftKey)){e.preventDefault();navigate(Number(a.dataset.lesson));return}
 const b=e.target.closest("button[data-action]");
 if(!b)return;
 let action=b.dataset.action;
 switch(action){
 case 'drawer':toggleDrawer();break;
 case 'setup':case 'mac':setup();break;
 case 'win':setup(true);break;
 case 'print':window.print();break;
 case 'present':present();break;
 case 'expand':expand();break;
 case 'play':play();break;
 case 'step':advance();break;
 case 'reset':reset();break;
 case 'yes':case 'no':answer(action);break;
 case 'reference':reference();break;
 case 'close':$('#modal').close();break;
 case 'next':navigate(idx+1);break;
 case 'prev':navigate(idx-1);break;
 case 'jump-code':{
   const el=$('#code'),toCode=el.getBoundingClientRect().top>innerHeight/2;
   (toCode?el:$('article')).scrollIntoView({block:'start'});
   b.innerHTML=ico(toCode?'screens':'source')+(toCode?'Diagram':'Code');b.setAttribute('aria-label',toCode?'Show diagram':'Code');break;}
 case 'copy':copyCode(b);break;
 case 'save':{const f=files[idx];download(f.code,f.name,'text/x-python');break;}
 case 'zip':download(Uint8Array.from(atob(archive),c=>c.charCodeAt(0)),'LangGraph-Chapter-18-Code.zip','application/zip');break;
 }
});
window.addEventListener('hashchange',()=>{if(expanded)expand();render();$('h1').focus({preventScroll:true})});
document.addEventListener('keydown',e=>{
 if($('#modal').open||e.metaKey||e.ctrlKey||e.altKey||e.shiftKey)return;
 if(e.key==='Escape'){
   if(expanded)expand();else if(mode)present();else if(document.body.classList.contains('drawer-open')){closeDrawer();$('#drawer-toggle').focus()}
   return;
 }
 if(e.target.matches('select, input, textarea, [contenteditable], pre'))return;
 if((mode||expanded)&&e.code==='Space'&&!e.target.closest("button, summary, a")){
   e.preventDefault();if(pos===steps.length-1)reset();else advance();
 }else if(mode&&!expanded&&['ArrowLeft','ArrowRight'].includes(e.key)){
  e.preventDefault();navigate(idx+(e.key==='ArrowLeft'?-1:1));
 }
});
const dv=$('#modal');dv.addEventListener('click',e=>{if(e.target!==dv)return;const box=dv.getBoundingClientRect();if(e.clientX<box.left||e.clientX>box.right||e.clientY<box.top||e.clientY>box.bottom)dv.close()});
window.addEventListener('resize',()=>{if(innerWidth>970)closeDrawer()});
window.addEventListener('beforeprint',()=>{
 if(expanded)expand();
 clearTimer();update();for(const d of $$('.talk details,.compare')){d.dataset.saved=String(d.open);d.open=true}
});
window.addEventListener('afterprint',()=>{for(const d of $$('details[data-saved]'))d.open=d.dataset.saved==="true"});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&timer){clearTimer();update()}});
if('scrollRestoration' in history)history.scrollRestoration='manual';
$(".skip").onclick=e=>{e.preventDefault();$("#lesson").focus();window.scrollTo(0,0)};
shell();render();
