// RUNNER
const $ = (s, root=document)=>root.querySelector(s);
const $$ = (s, root=document)=>Array.from(root.querySelectorAll(s));
const esc = v=>String(v).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const number = i=>String(i).padStart(2,'0');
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
const lessonNum=()=>single||Math.max(0,lessons.findIndex(l=>l.id===location.hash.slice(1)));
let idx=lessonNum(),demo=0,pos=-1,steps=[],timer=0,mode=0,expanded=false,original=false;
const board = ()=>$(".paper");
const linkFor=i=>single?stems[i]+'.html':'#'+lessons[i].id;
const nav=()=>lessons.map((l,i)=>{
 let group=({1:'Getting started',5:'Decisions & loops',8:'Functions',13:'Collections',18:'Objects & testing'})[i];
 return (group?`<div class="rail-label">${group}</div>`:'')+`<a href="${linkFor(i)}" data-lesson="${i}"><span class="num">${i?number(i):ico("book")}</span><span>${esc(l.menu)}</span></a>`;
}).join('');
function shell(){
 $('#regular').innerHTML=`<div class="row">${thin("drawer","menu","Open chapter menu")}<a href="${linkFor(0)}" class="brand" data-lesson="0">${logo}AI Tester Blueprint<span class="chapter">Chapter 11</span></a></div><div class="tools">${btn("setup","terminal","Python setup","btn plain setup")}${btn("zip","download","Download code","btn zip","Download code")}${btn("present","present","Present","btn primary","Present")}</div>`;
 $('#drawer-toggle')?.removeAttribute('hidden');
 $('[data-action="drawer"]').id='drawer-toggle';
 $('#drawer-toggle').setAttribute("aria-controls","rail");
 $('#drawer-toggle').setAttribute("aria-expanded","false");
 $('#rail').innerHTML=`<div class="rail-title">Chapter outline<span>21 lessons</span></div>
 <div class="search-wrap">${ico("ref")}<input id="find" aria-label="Find a lesson or file" placeholder="Find a lesson or file" type="search"></div>
 <div id="no-match" class="footnote" hidden>No lessons found.</div><nav class="topics" aria-label="Lessons">${nav()}</nav><div class="ref-actions">${btn("reference","ref","Quick reference","ref-btn")}${btn("print","print","Print lesson","ref-btn")}</div><div class="rail-extra"><b>Practice files</b><p>${totalExamples} classroom examples and 185 original Python scripts</p><button class="text-btn" data-action="zip" style="margin-top:9px">Get the ZIP ${ico("download")}</button></div>`;
 $('#scrim').dataset.action="drawer";
}
function presentNav(){
 $('.present-bar').innerHTML=`<div class="row">${thin("prev","back","Previous lesson")}<span class="count">${idx?'Lesson '+number(idx)+' / 21':'Overview'}</span>${thin("next","next","Next lesson")}</div><div class="row"><span class="footnote hint" style="margin:0">← → lessons &nbsp; · &nbsp; Space to step</span>${btn("jump-code","source","Code","btn")}${btn("present","close","Exit","btn primary","Exit presentation")}</div>`;
 $('.present-bar [data-action="prev"]').disabled=idx===0;
 $('.present-bar [data-action="next"]').disabled=idx===21;
}
const rule=`<svg class="under" aria-hidden="true" preserveAspectRatio="none" viewBox="0 0 290 16"><path d="M3 12Q133 -1 286 8Q205 5 165 12Q239 4 285 10" fill="none" stroke="#b49afa" stroke-width="3" stroke-linecap="round"/><path d="M23 15Q135 4 256 11" fill="none" stroke="#ccbaff" stroke-width="1.7" stroke-linecap="round"/></svg>`;
function paper(l){
 return `<figure class="paper" aria-label="${esc(traces[idx][demo][1])}. Illustrated walkthrough."><div class="dots"><div class="paper-head">
 <div class="paper-name">${doodle("pencil",26,-4)}${esc(traces[idx][demo][1])}</div>
 <div class="one-line">${scenarios[idx].length?`<label class="scenario"><span class="sr">Choose a scenario</span><select aria-label="Choose a scenario" id="scenario">${scenarios[idx].map((name,j)=>`<option value="${j}">${esc(name)}</option>`).join('')}</select>${ico('down')}</label>`:''}${thin("expand","expand","Enlarge diagram")}</div></div>
 ${sketch(idx)}${sketch(idx,true)}
 </div>
 <figcaption class="paper-bottom"><div class="demo-nav">${btn("play","play","Play demo","btn primary")}${btn("step","step","Step","btn","Step")}${btn("reset","reset","","icon-btn plain","Reset demo")}</div>
 <div class="caption" role="status" aria-live="polite"></div></figcaption>
 </figure>`;
}
function highlight(s) {
 const split=/(#[^\n]*|(?:f|r)?'(?:[^'\\\n]|\\.)*'|(?:f|r)?"(?:[^"\\\n]|\\.)*"|\b(?:def|lambda|finally|del|return|for|from|import|in|if|elif|else|class|while|try|except|with|as|is|not|and|or|True|False|None|async|await|raise|break|continue|pass)\b|[a-zA-Z_]\w*(?=\())/g;
 return s.split(split).map((x,j)=>{
   if(!(j%2)) return esc(x);
   const kind=x.startsWith("#")?"com":/^(?:f|r)?["']/.test(x)?"str":/^(def|lambda|finally|del|return|for|from|import|in|if|elif|else|class|while|try|except|with|as|is|not|and|or|True|False|None|async|await|raise|break|continue|pass)$/.test(x)?"kw":"fn";
   return `<span class="${kind}">${esc(x)}</span>`;
 }).join('');
}
const snippet=x=>`<pre class="snippet" tabindex="0"><code>${highlight(x)}</code></pre>`;
function lessonBody(l){
 let blocks=`<section class="blocks"><h2>${esc(l.section)}</h2><div class="grid">${l.points.map(([key,t,d,e],i)=>`<div class="building"><h3>${doodle(key,42,[-7,4,-4][i])}${esc(t)}</h3><p>${esc(d)}</p><code>${esc(e)}</code></div>`).join('')}</div>
 <p class="story">${esc(l.story)}</p></section>`;
 let theory=l.build?`<section class="recipe"><h2>${idx?'Build it line by line':'How does it work?'}</h2><ol class="recipe-list">${l.build.map(([t,d,c])=>`<li><h3>${esc(t)}</h3><p>${esc(d)}</p>${snippet(c)}</li>`).join('')}</ol></section>`:`<section class="focus"><h2>${esc(l.focus)}</h2><p>${esc(l.explain)}</p>${snippet(l.key)}</section>`;

 return blocks+theory+`<div class="line">${doodle("bulb",38)}<p>${esc(l.line)}</p></div>`+
 `<section id="code"><div class="section-row"><h2>${idx?'Run the Python example':'Run the report example'}</h2>${btn("setup","terminal","Python setup","text-btn")}</div>
 ${idx?`<div class="code-tabs" role="group" aria-label="Python version"><button data-action="simple" aria-pressed="true">Classroom code</button><button data-action="original" aria-pressed="false">Original files</button></div>`:""}
 <div id="listing"></div>
 </section>
 <section class="talk"><h2>Ask the class</h2><p class="question">${esc(l.q)}</p><details><summary>Reveal answer${ico("down")}</summary><div class="detail-body">${esc(l.a)}</div></details><h3>Try it yourself</h3><p>${esc(l.try)}</p></section>
 <div class="bottom-links"><span>AI Tester Blueprint · Chapter 11${idx?" · "+number(idx):""}</span><a href="${repo}${idx?'/'+files[idx].originals[0].folder.split('/')[0]:''}" rel="noopener noreferrer" target="_blank">View source on GitHub ${ico("external")}</a></div>
 <div class="book-nav">${idx?`<a class="btn" href="${linkFor(idx-1)}" data-lesson="${idx-1}">${ico('back')} Previous</a>`:btn("reference","ref","Quick reference","text-btn")}
 ${idx<21?`<a class="btn primary" href="${linkFor(idx+1)}" data-lesson="${idx+1}">${idx?"Next":"Start lesson 01"} · ${esc(lessons[idx+1].menu)} ${ico("next")}</a>`:`<a class="btn primary" href="${linkFor(0)}" data-lesson="0">${ico("book")} Back to overview</a>`}</div>`;
}
let sourceIndex=0;
function selectedFile(){return original?files[idx].originals[sourceIndex]:files[idx].choices[demo]}
const repo="https://github.com/PramodDutta/AITesterBlueprint3x/tree/main/chapter_11_Python_Learning";
function chooseDemo(n){
 const wasExpanded=expanded;
 if(wasExpanded)expand();
 demo=Number(n);original=false;
 board().outerHTML=paper(lessons[idx]);
 $("#scenario").value=String(demo);
 if(wasExpanded)expand();
 reset(); listing();
}
function command(f,py="python3"){
 return (f.cwd?"cd "+f.cwd+"\n":"")+py+(f.test?" -m pytest -q ":" ")+f.path;
}
const edits=new Map();
const currentCode=()=>original?selectedFile().code:(edits.get(selectedFile().name)??selectedFile().code);
let worker, deadline;
function stopRun(){
 clearTimeout(deadline);
 if(worker)worker.terminate();
 worker=null;
}
function showResult(data){
 const el=$('#result');
 el.hidden=false;
 el.classList.toggle('problem',data.ok===false);
 $('.micro',el).textContent=data.stage||(data.ok?'Your output':'Check this run');
 $('pre',el).textContent=data.stage?'':(data.output.trimEnd()||'No console output.');
 if(!data.stage){
   stopRun();
   $('#run').disabled=false;
   $('#stop').hidden=true;
   $('#editor').readOnly=false;
 }
}
function runCode(){
 stopRun();
 const f=selectedFile();
 $('#editor').readOnly=true;$('#run').disabled=true;$('#stop').hidden=false;
 showResult({stage:'Loading Python from jsDelivr…'});
 const url=URL.createObjectURL(new Blob([workerSource],{type:"text/javascript"}));
 try{
   worker=new Worker(url);
   worker.onmessage=e=>showResult(e.data);
   worker.onerror=()=>showResult({ok:false,output:'Browser Python could not start. Try the ZIP and Python setup for a local run.'});
   worker.postMessage({name:f.name,code:currentCode(),support:f.support||{},test:f.test});
   deadline=setTimeout(()=>showResult({ok:false,output:"Stopped after 60 seconds. Check the network or look for an endless loop."}),60000);
 }catch(e){showResult({ok:false,output:String(e)})}
 finally{URL.revokeObjectURL(url)}
}
function listing(){
 stopRun();
 const f=selectedFile(),name=f.name;
 const choices=original?files[idx].originals.map(o=>[...o.folder.split('/').slice(1),o.name].join(' / ')):scenarios[idx];
 const selected=original?sourceIndex:demo;
 const tip=original?f.tip:idx?'Based on '+f.source+'.':f.source;
 const samples=f.inputs?.length?`<p><b>Sample inputs</b> &nbsp;${f.inputs.map(esc).join(" → ")}</p>`:"";
 const support=Object.entries(f.support||{}).map(([file,code])=>`<details class="support"><summary>${ico('source')}${esc(file)}${ico('down')}</summary><div class="detail-body">${snippet(code||"# This file is empty.")}</div></details>`).join("");
 const editTools=original?"":`<div class="edit-tools">
   ${btn("edit","source","Edit & run","btn primary")}
   <span class="footnote">Optional browser Python loads online. The code ZIP works locally.</span>
 </div>
 <div id="playground" hidden>
   <p class="footnote">Edit the example, then choose Run. This loads <a href="https://pyodide.org/en/stable/usage/webworker.html" target="_blank" rel="noopener noreferrer">Pyodide</a> from jsDelivr. Python runs in your browser with temporary files. Only run trusted code. Changes last until you reload.</p>
   <div class="file-actions"><button class="btn primary" id="run" data-action="run">${ico('play')} Run ${f.test?"pytest":"Python"}</button><button class="btn" id="stop" data-action="stop" hidden>Stop</button>${btn('restore','reset','Restore code','btn')}${btn('done','','Close editor','btn')}</div>
   <div id="result" hidden class="out" aria-live="polite"><div class="micro"></div><pre></pre></div>
 </div>`;
 $("#listing").innerHTML=`<div class="run-how">
 <select class="demo-pick" id="filepick" aria-label="Choose Python example">${choices.map((v,j)=>`<option value="${j}" ${j===selected?"selected":""}>${esc(v)}</option>`).join('')}</select>
 <p>${original?"Original course file. ":""}${esc(tip)}</p>${samples}
 <p class="footnote">Run from the extracted Python-11-Code folder</p><code>${esc(command(f))}</code></div>
 ${support?`<p class="footnote">Companion files included in the ZIP and the browser run</p>${support}`:""}
 <div class="codebox"><div class="codebar"><div class="one-line">${ico('source')}${esc(name)}</div><div class="file-actions">${btn("copy","copy","Copy","btn","Copy Python")}${btn("save","download",".py","btn","Download Python file")}</div></div>
 <pre id="source" tabindex="0" aria-label="Python code"><code>${highlight(currentCode())}</code></pre>
 ${original?'':`<textarea id="editor" aria-label="Edit Python code" spellcheck="false" rows="${Math.min(24,f.code.split('\n').length+1)}" autocapitalize="none" autocomplete="off" hidden></textarea>`}</div>
 ${editTools}
 <div class="out ${f.expected?'problem':''}"><div class="micro">${ico('terminal')}${f.expected?"Error to investigate":original?"Sample run":"Expected output · classroom code"}</div><pre>${esc(f.output)}</pre></div><p class="footnote">Checked with Python 3.12. ${original?"The diagram follows the classroom version. The original files are preserved in the ZIP.":"The diagram and expected output follow the unedited code."}</p>`;
 for(const b of $$('.code-tabs button')) b.setAttribute('aria-pressed',String(original===(b.dataset.action==="original")));
}
function showEditor(){
 $('#source').hidden=true;$('#editor').hidden=false;$('.edit-tools').hidden=true;$('#playground').hidden=false;
 $('#editor').value=currentCode();
 $('#editor').focus({preventScroll:true});
 $('.codebox').scrollIntoView({block:"start"});
}
document.addEventListener("input",e=>{
 if(e.target.id==="editor"){
   edits.set(selectedFile().name,e.target.value);
   $('#result').hidden=true;
 }
});
document.addEventListener('change',ev=>{
 let t=ev.target;
 if(t.id==="scenario"){chooseDemo(t.value);$("#scenario").focus({preventScroll:true})}
 if(t.id==="filepick"){
   if(original){sourceIndex=Number(t.value);listing()}else chooseDemo(t.value);
   $("#filepick").focus({preventScroll:true});
 }
});

function filterLessons(){
 const q=$('#find').value.trim().toLowerCase();
 let count=0;
 for(const a of $$('.topics a')){
   const n=Number(a.dataset.lesson),l=lessons[n];
   const index=[number(n),l.menu,l.title,l.tag,l.lead,l.story,searchKeywords[n]].join(" ").toLowerCase();
   a.hidden=!index.includes(q); if(!a.hidden)count++;
 }
 for(const label of $$('.topics .rail-label'))label.hidden=!!q;
 $('#no-match').hidden=count>0;
}
document.addEventListener('input',e=>{if(e.target.id==="find")filterLessons()});
document.addEventListener('keydown',e=>{
 if(e.target.id==="find"&&e.key==="Enter"){
   const first=$('.topics a:not([hidden])');
   if(first)navigate(Number(first.dataset.lesson));
 }
});
function render(){
 clearTimer();idx=lessonNum();demo=0;pos=-1;original=false;sourceIndex=0;expanded=false;
 const l=lessons[idx];
 document.title=l.title+" · Python · Chapter 11";
 const title=esc(l.title).replace(esc(l.accent),`<span class="accent">${esc(l.accent)}${rule}</span>`);
 const tag=idx?`Lesson ${number(idx)} <i></i> ${esc(l.tag)}`:esc(l.tag);
 $("#lesson").innerHTML=`<article class="${idx?"lesson-page":"overview"}"><div class="intro"><div class="eyebrow">${tag}${idx?btn("scroll-code","source","View code","text-btn"):""}</div><h1 tabindex="-1">${title}</h1><p class="lead">${esc(l.lead)}</p>${idx?'':plane}</div>${paper(l)}${lessonBody(l)}</article>`;
 for(const a of $$('.topics a')){if(Number(a.dataset.lesson)===idx)a.setAttribute("aria-current","page");else a.removeAttribute("aria-current")}
 presentNav();listing();reset();
 sourceIndex=0;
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
 clearTimer();steps=stepsFor(idx,demo);pos=-1;

 update();
}
function update(){
 const now=steps[pos],last=pos===steps.length-1;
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
 let msg=now?now[1]:demo?traces[idx][demo][2]:lessons[idx].hint;
 $('.caption').innerHTML=(pos<0?"":`<strong>${pos+1} / ${steps.length}</strong>`)+`<span>${esc(msg)}</span>`;

 const play=$('[data-action="play"]'),label=timer?"Pause":last?"Replay":pos>=0?"Continue":"Play demo";
 play.innerHTML=ico(timer?'pause':last?'reset':'play')+label;
 play.setAttribute('aria-label',label);play.title=label;
 $('[data-action="step"]').disabled=last;
}
function advance(auto=false){
 clearTimer();
 if(pos>=steps.length-1){update();return}
 pos++;
 if(auto&&pos<steps.length-1)timer=setTimeout(()=>advance(true),2350);
 update();
}
function play(){
 if(timer){clearTimer();update();return}
 if(pos===steps.length-1)reset();
 advance(true);
}
function modal(title,body){
 clearTimer();update();
 let d=$("#modal");d.innerHTML=`<div class="section-row"><h2 id="dialog-title">${title}</h2>${thin("close","close","Close dialog")}</div>${body}`;
 if(!d.open)d.showModal();d.scrollTop=0;
}
function setup(win=false){
 const py=win?"py":"python3",f=selectedFile();
 const extras=f.test?"pytest":!original?"":({"132_Ecap_NICE.py":"python-dotenv","176_Env.py":"python-dotenv","164.py":"requests","179.py":idx===20?"pandas":""})[f.name];
 modal("Run the Python files",`<p>Choose <b>Edit &amp; run</b> under classroom code to use browser Python online. For a local run, follow the steps below with Python 3.12.</p>
 <h3>1. Get the files</h3><p>Download the ZIP, extract it, then open a new terminal in <code>Python-11-Code</code>. Use only dummy data for login and environment examples.</p>
 <div class="code-tabs"><button data-action="mac" aria-pressed="${!win}">macOS / Linux</button><button data-action="win" aria-pressed="${win}">Windows</button></div>
 <h3>2. Run the selected example</h3>
 ${snippet(py+" --version\n"+(extras?py+" -m venv .venv\n"+(win?".venv\\Scripts\\Activate.ps1":"source .venv/bin/activate")+"\npython -m pip install "+extras+"\n":"")+command(f,extras?"python":py))}
 ${f.inputs?.length?`<p>Use these inputs in order. ${f.inputs.map(esc).join(" → ")}</p>`:""}
 ${f.tip?`<p>${esc(f.tip)}</p>`:""}
 <h3>3. Change one thing</h3><p>Save a copy, edit one value and run the last command again. Find the classroom results in <code>outputs</code>. The ZIP includes ${totalExamples} examples, support files and all 185 original scripts.</p>
 ${idx===21?'<p>Run the original suite from Python-11-Code with <code>python -m pytest -q chapter_11_Python_Learning/ex_21_PyTest</code>. Expect three passes and one failure. Compare it with the classroom tests.</p>':''}
 ${btn("zip","download","Download code","btn primary")}`)
}
function reference(){
 const pairs=[["print","Show a result. Use sep for the gap between values and end for what follows the last one."],["Names","A variable refers to a value. Python keywords such as class and for have a reserved meaning."],["Input","input() returns text. Use int('10') to make a number and str(10) to make text."],["Math","5 // 2 gives the floor quotient 2. 5 % 2 gives the remainder 1."],["Choices","if tests a condition. match tries patterns and case _ catches any remaining value."],["Loops","range(1, 5) yields 1, 2, 3 and 4. break exits. continue skips to the next iteration."],["Functions","def names a function. return sends a value back to the caller. Assignment usually creates a local name."],["Decorator","@log above def test is shorthand for test = log(test)."],["Lambda","lambda x: x * 3 is a function with one expression."],["List  [ ]","Keep items in order, allow duplicates and change individual items."],["Tuple  ( )","Keep items in order with fixed slots. Use a trailing comma for one item."],["Set  { }","Keep unique values. Use set() for an empty set. A frozenset cannot be updated."],["map","Apply a function to each item. Collect the results with list()."],["filter","Keep each item that passes the condition."],["Dict  {k: v}","Find a value by key. Use .get(key, default) for an optional field."],["zip","Pair items by position. The shortest input sets the length unless you use strict=True."],["OOP","A class defines behavior. Each instance can store its own values on self. A subclass can override a method."],["Errors","try a risky operation. Catch a specific error with except. Use finally for cleanup."],["Imports","A module can be a Python file. A package groups related modules."],["Files","Use with open(...) as file to close a file when the block ends. Check spelling, case and working folder."],["pytest","A test_ function can use assert to compare actual and expected values. Run python -m pytest -q for a short report."]];
 modal("Python quick reference",`<dl class="defs">${pairs.map(([k,v])=>`<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join('')}</dl><h3>Teach with the diagram</h3><p>Choose an example above the diagram. Use Step for one action or Play demo to follow the sequence. In Present mode, use the arrow keys to switch lessons, Space to advance the trace and Esc to exit.</p>`)
}

function download(payload,filename,type) {
 const a=document.createElement('a');
 const url=URL.createObjectURL(new Blob([payload],{type}));
 a.href=url;a.download=filename;document.body.append(a);a.click();a.remove();
 setTimeout(()=>URL.revokeObjectURL(url),30000);
}
async function copyCode(b){
 let copied=false;
 try{await navigator.clipboard.writeText(currentCode());copied=true}catch{
  const r=document.createRange();r.selectNodeContents($('.codebox code'));const s=getSelection();s.removeAllRanges();if($('#editor')&&!$('#editor').hidden)$('#editor').select();else s.addRange(r);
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
 $('#find').value='';filterLessons();
 if(j<0||j>21)return;
 if(expanded)expand();
 if(idx!==j){if(single)location.href=linkFor(j);else location.hash=lessons[j].id}
 else{closeDrawer();window.scrollTo(0,0)}
}
function toggleDrawer(){
 const isOpen=document.body.classList.toggle("drawer-open");$('#drawer-toggle').setAttribute('aria-expanded',isOpen);
 if(isOpen)$('.topics a[aria-current]').focus();
}
document.addEventListener("click",e=>{
 if(e.target.matches(".skip")){e.preventDefault();$("h1").focus();return}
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
 case 'reference':reference();break;
 case 'close':$('#modal').close();break;
 case 'next':navigate(idx+1);break;
 case 'prev':navigate(idx-1);break;
 case 'jump-code':{
   const el=$('#code'),toCode=el.getBoundingClientRect().top>innerHeight/2;
   (toCode?el:$('article')).scrollIntoView({block:'start'});
   b.innerHTML=ico(toCode?'screens':'source')+(toCode?'Diagram':'Code');b.setAttribute('aria-label',toCode?'Show diagram':'Code');break;}
 case 'edit':showEditor();break;
 case 'run':runCode();break;
 case 'stop':showResult({ok:false,output:"Run stopped."});break;
 case 'restore':stopRun();edits.delete(selectedFile().name);listing();showEditor();break;
 case 'done':listing();$('[data-action="edit"]').focus({preventScroll:true});break;
 case 'copy':copyCode(b);break;
 case 'save':{const f=selectedFile();download(currentCode(),f.name,'text/x-python');break;}
 case 'scroll-code':$('#code').scrollIntoView({block:"start"});break;
 case 'zip':download(Uint8Array.from(atob(archive),c=>c.charCodeAt(0)),'Python-11-Code.zip','application/zip');break;
 case 'original':case 'simple':original=action==="original";listing();break;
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
 clearTimer();update();for(const d of $$('.talk details,.compare:not(.source-art)')){d.dataset.saved=String(d.open);d.open=true}
});
window.addEventListener('afterprint',()=>{for(const d of $$('details[data-saved]'))d.open=d.dataset.saved==="true"});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&timer){clearTimer();update()}});
if('scrollRestoration' in history)history.scrollRestoration='manual';
shell();render();
