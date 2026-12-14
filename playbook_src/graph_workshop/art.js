// Ink drawings use a 48-unit grid. Text stays selectable and scales with the diagram.
const marks = {
 file:'<path fill="#b1ebcd" d="M8 10L33 5l6 34-26 4Z"/><path fill="#fafffd" d="M13 5Q25 5 33 4l8 9-1 28q-13-.5-27 1z"/><path fill="#80d8b3" d="M32 5l.5 9 8-1"/><path d="M19 19l14-.4M19 25l15-.2M19 31l9-.2"/>',
 note:'<path fill="#b3e7d3" d="M3 11l30-6 7 33-31 5Z"/><path fill="#fbfefc" d="M11 6l31 4-4 32-31-4z"/><path d="M17 17l17 2M16 23l13 1.5M15 30l14 1.4"/>',
 node:'<path fill="#f9d769" d="M5 13l7-7 29 1 2 30-7 6L6 42z"/><path fill="#fff4b8" d="M5 13l31 .4.2 29L6 42z"/><path d="M35 14l6-7M1 27l11-.4m17 0 15-.6"/><circle cx="21" cy="27" r="6" fill="#f8d869"/>',
 edge:'<path d="M6 36C31 39 11 9 39 11M30 3l11 8-10 9" stroke-width="3.3"/><circle fill="#bcadff" cx="6" cy="36" r="4"/><path d="M23 37l3 4M27 32l7 2M8 15l-4-1" stroke="#8058d6"/>',
 browser:'<path fill="#fffefb" d="M4 8q17-1 37-1l.6 28-37 1z"/><path fill="#c4bafe" d="M4 8l37-1 .2 8-37 .5z"/><path d="M9 11.9h.3m4.4-.1h.2m4.1-.1h.2M12 24l4 4 7-8"/><path fill="#fff" d="M28 22l15 10-7 1 5 8-4 2-5-8-4 5z"/>',
 play:'<path fill="#fefdf9" d="M40 14C49 31 35 45 19 42S-2 20 11 10q16-13 29 4Z"/><path d="M20 15l13 9-14 8Z" fill="#bfafff"/>',
 check:'<path fill="#fbfffe" d="M37 12C29 3 13 5 7 16s0 25 14 26c15 1 24-11 20-22"/><path d="M14 23l8 8Q30 18 43 8" stroke="#168b60" stroke-width="4.2"/>',
 bug:'<path d="M10 20l-5-5m5 13-6 1m8 6-5 6m31-22 4-5m-4 13 6 1m-9 7 6 6M18 11l-4-6m15 5 4-6"/><path fill="#fffaf6" d="M15 17q0-8 8-8t9 8"/><path fill="#ff9a86" d="M13 17l21-1q9 24-10 26C10 42 7 30 13 17Z"/><path d="M23 18l1 23m-8-16h1m13 0h1m-14 8h1m11-1h1" />',
 loop:'<path d="M41 17C34 1 8 3 6 23m-3-8 3 10 10-4m-9 9c6 18 33 16 35-4m2 8-2-10-10 4"/><path d="M22 15l9 8-10 8Z" fill="#beadff"/>',
 split:'<path d="M10 22C23 22 19 9 35 9M10 22c13 0 9 15 25 15M10 22h25"/><circle fill="#c2afff" cx="9" cy="22" r="5"/><path fill="#ffe591" d="M34 5l9 .4v8l-9-.4zm0 13h9v8l-9-.3zm0 15 9-.2v8h-9z"/>',
 join:'<path d="M11 9c16 0 11 14 25 14M11 37c16 0 11-14 25-14M11 23h25"/><circle fill="#9ddac1" cx="37" cy="23" r="6"/><path fill="#ffdf7e" d="M4 5l9 .2v8l-9-.4zm0 14h9v8l-9-.3zm0 14l9-.2v8H4z"/>',
 tag:'<path fill="#b4ebd5" d="M4 8L22 5l22 21-17 17L5 24Z"/><circle cx="14" cy="15" r="3.9" fill="#fff"/><path d="M20 28l8-8m-4 13 8-9"/>',
 search:'<path fill="#e9f6ff" d="M29 8C9-2-4 23 12 33 27 43 44 21 29 8Z"/><path d="M13 19q1-5 6-6" stroke="#808fe5"/><path fill="#a895fd" d="M28 32l5-4 12 12-5 4Z"/>',
 pause:'<path fill="#ffcd8a" d="M41 15C31-3 4 5 5 25s30 24 37 6q3-9-1-16Z"/><path fill="#fff9ef" d="M17 16l4-.4V32h-4zm10 0 4-.4V32h-4z"/>',
 ai:'<path fill="#d2c8ff" d="M6 14l35-1 1 24-35 1Z"/><path d="M24 12V7M3 19v11m42-11v9M16 22v3m15-3v3m-11 6q4 4 9 0" stroke-width="3"/><circle cx="24" cy="5" r="3" fill="#b3a4ff"/>',
 tool:'<path fill="#fff3c2" d="M36 4Q17 2 21 20L5 35q-4 10 7 8l17-18q16 1 14-16l-8 8-6-6Z"/><path d="M10 38l3-3"/>',
 flag:'<path d="M11 44L10 6"/><path fill="#beafff" d="M10 7q8-5 16-1t15 0l1 21q-7 4-15 0t-16 2z"/>',
 cup:'<path d="M13 9l22-1c2 29-20 35-22 1Z" fill="#ffe188"/><path d="M13 12H5q1 12 11 12M36 11h7q-1 11-11 13M24 32v8m-10 2 21-.5"/>',
 pencil:'<path fill="#ffe68b" d="M6 33L31 6l10 10-26 26-12 2Z"/><path d="M6 33l10 8m-6-4L35 11M4 40l4 3"/><path fill="#fcacb5" d="M28 10l7-7q2-3 10 8l-7 7z"/>',
 bulb:'<path fill="#ffe387" d="M17 33C15 27 7 25 10 15S26 2 34 11s1 17-3 21z"/><path d="M17 37l14-1m-13 5 11-1m-7 5h4m-4-13-2-12 4 4 5-5-3 13M6 8 3 5m38 3 4-4m-4 17 5 1M6 21l-4 2" />'
};
function drawMark(key,x=0,y=0,w=42,angle=0){
 return '<g transform="translate('+x+' '+y+') rotate('+angle+') scale('+(w/48)+') translate(-24 -24)" fill="none" stroke="#222337" stroke-width="2.35" stroke-linejoin="round" stroke-linecap="round">'+marks[key]+'</g>';
}
function doodle(k,w=44,a=-5){
 return '<svg aria-hidden="true" width="'+w+'" height="'+w+'" viewBox="-26 -26 52 52">'+drawMark(k,0,0,48,a)+'</svg>';
}
const logo = '<svg viewBox="0 0 46 44" role="presentation" width="42" height="42" fill="none" stroke="#232039" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.4"><path d="M11 14Q19 24 31 20M12 33L32 22"/><path d="M3 3l14 1-1 13-13-1z" fill="#b3a0ff"/><path d="M35 11l9 9-9 10-10-10z" fill="#ffda67"/><path d="M13 26c-9-3-15 9-7 14 9 4 16-9 7-14z" fill="#8ddfc0"/><path d="M26 4l-2 3m10-1-2 1" stroke="#8054da"/></svg>';
const plane = '<svg viewBox="0 0 210 113" aria-hidden="true" class="plane" fill="none" stroke-linecap="round" stroke-linejoin="round"><path stroke="#8a79d5" stroke-width="2.2" stroke-dasharray="5 7" d="M5 88C31 100 100 90 84 70 68 53 42 85 76 98q35 12 68-37"/><g transform="rotate(6 160 43)" stroke="#33215d" stroke-width="2.2"><path fill="#d7ceff" d="M119 44Q150 30 194 9L171 77 149 57 136 68 138 49Z"/><path fill="#b1a0ff" d="M146 55l-10 13 2-19 55-40z"/><path d="M136 68l9-15 48-43-46 44 25 23" fill="#8f72ee"/><path d="M147 54l46-44-22 66z" fill="#e0d9fd"/><path d="M142 40l25-15m3 43 5-17" stroke-width="1.6" stroke="white"/></g><path stroke="#6541c8" stroke-width="2" d="M99 22l8 1m-5-5 1 10m85 54 10-1m-5-5 1 10"/><path fill="#ffdd75" stroke="#534075" stroke-width="1.6" d="M63 28q3 11 10 11-9 2-11 11 0-9-9-10 8-1 10-12Z"/></svg>';

const palette = {job:"#ffe79b",fork:"#ffccdb",memory:"#bfeed9",human:"#ffcf9f",model:"#d9d3ff",sky:"#cce7ff",pass:"#c6efd9",fail:"#ffdad2",neutral:"#fffdf9",begin:"#dbf6e9",finish:"#e5dfff"};
const ink="#242437",violet="#6741cb",green="#12724e",rose="#bc3c58";
function sketch(i,small=false) {
 let width=small?420:1000,height=small?564:294, nodes={}, links=[], extras=[], paths=[];
 let uid='w'+i+(small?'m':'d');
 const text=(x,y,t,fs=28,c=ink,r=0,cl="pen")=>'<text class="'+cl+'" fill="'+c+'" font-size="'+fs+'" text-anchor="middle" transform="translate('+x+' '+y+') rotate('+r+')" y="'+(fs*.32)+'">'+t+'</text>';
 const path=(d,c=ink,k=2.8,dash='')=>'<path d="'+d+'" fill="none" stroke="'+c+'" stroke-width="'+k+'" stroke-linecap="round" stroke-linejoin="round" '+(dash?'stroke-dasharray="'+dash+'"':'')+'/>';
 function arrowTip(x,y,dx,dy,c=ink,size=1){
   let rot=Math.atan2(dy,dx)*180/Math.PI;
   return '<g transform="translate('+x+' '+y+') rotate('+rot+') scale('+size+')">'+path("M-14 -7 Q-6 -2 0 0 Q-6 3 -13 8",c,3.1)+'</g>';
 }
 // Notes and thin pointers are annotations, separate from graph edges.
 function note(x,y,t,rot=-4,c=violet,size=30){extras.push(text(x,y,t,size,c,rot,"script"))}
 function leader(x,y,cx,cy,X,Y,col=violet){
    extras.push(path("M"+x+" "+y+" Q"+cx+" "+cy+" "+X+" "+Y,col,2.25)+arrowTip(X,Y,X-cx,Y-cy,col,.72))
 }
 function ticks(x,y,rot=-5,c=violet){extras.push('<g transform="translate('+x+' '+y+') rotate('+rot+')">'+path("M0 -7l-2 -11M6 -5l7 -10M11 2l11 -2",c,2.8)+'</g>')}
 function add(id,x,y,w,h,t,kind='job',icon='',fs=28,angle=0,shape="box"){
  nodes[id]={id,x,y,w,h,t,kind,icon,fs,angle,shape};
 }
 function term(id,x,y,w=small?91:105,h=small?44:64){
    add(id,x,y,w,h,id=="start"?"START":"END",id=="start"?"begin":"finish","",small?22:26,id=="start"?-3:2,"oval");
 }
 function fork(id,x,y,w,h,t,fs=26){add(id,x,y,w,h,t,"fork","",fs,-1,"diamond")}
 function label(x,y,t,col=violet,fs=25,rot=-3){extras.push(text(x,y,t,fs,col,rot,"script"))}
 function side(n,s,plus=5){
    return [n.x+(s=='r'?1:s=='l'?-1:0)*(n.w/2+plus),n.y+(s=='b'?1:s=='t'?-1:0)*(n.h/2+plus)];
 }
 function connect(a,b,from='r',to='l',control=null,dash='') {
   let [x,y]=side(nodes[a],from,6),[u,v]=side(nodes[b],to,8);
   let c=control;
   if(!c){
     let m=(u-x),n=(v-y);
     if(from==='r'||from==='l'){
       c=[x+m*.48,y+(Math.abs(n)<2?-2:0),u-m*.43,v+(Math.abs(n)<2?1:0)];
     }else{c=[x-1,y+n*.52,u+1,v-n*.5]}
   }
   let d='M'+x+' '+y+' C'+c.join(' ')+' '+u+' '+v;
   paths.push('<g data-from="'+a+'" data-to="'+b+'" class="wire">'+path(d,"currentColor",small?2.5:3,dash)+arrowTip(u,v,u-c[2],v-c[3],"currentColor",small?.77:1)+'</g>');
 }
 function across(ids,vertical=small){
    const arr=ids.split(' ');
    arr.slice(1).forEach((b,j)=>vertical?connect(arr[j],b,'b','t'):connect(arr[j],b));
 }
 function stateNote(x,y,w,t){
   const h=small?46:55;
   add('state',x,y,w,h,t,"memory","file",small?21:25,-1.3,'state');
 }
 function outline(n) {
   const {shape,w,h,id}=n, a=w/2,b=h/2;
   if(shape=='oval')return 'M-'+a+' 0 C-'+(a+3)+' -'+(b*1.28)+' '+(a-2)+' -'+(b*1.38)+' '+a+' 0 C'+(a+2)+' '+(b*1.31)+' -'+(a+1)+' '+(b*1.37)+' -'+a+' -1 Z';
   if(shape=='diamond')return 'M-'+a+' 0 Q-'+(a*.49)+' -'+(b*.54)+' 0 -'+b+' Q'+(a*.6)+' -'+(b*.42)+' '+a+' 0 Q'+(a*.54)+' '+(b*.5)+' 0 '+b+' Q-'+(a*.46)+' '+(b*.55)+' -'+a+' 0Z';
   const r=Math.min(11,b*.3);
   return 'M'+(-a+r)+' '+(-b)+' Q-16 '+(-b-2)+' '+(a-r)+' '+(-b)+' Q'+(a+.4)+' '+(-b)+' '+a+' '+(-b+r)+' L'+(a-1)+' '+(b-r)+' Q'+a+' '+(b+1)+' '+(a-r)+' '+b+' Q10 '+(b-2)+' '+(-a+r)+' '+(b+1)+' Q'+(-a)+' '+(b+1)+' '+(-a)+' '+(b-r)+' L'+(-a-1)+' '+(-b+r)+' Q'+(-a-2)+' '+(-b-1)+' '+(-a+r)+' '+(-b)+'Z';
 }
 function renderNode(n) {
   const {x,y,w,h,t,id,kind,shape,icon,fs,angle}=n,a=w/2,b=h/2, d=outline(n);
   let lines=t.split('|'), vertical=icon&&h>=94, iconSize=vertical?Math.min(55,h*.49):Math.min(small?30:43,h*.64,w*.25);
   let tx=icon&&!vertical?(iconSize+5)/2:0,ty=vertical?(iconSize+8)/2:0;
   if(shape=='state'&&icon) tx=(iconSize+2)/2;
   let inner=icon?drawMark(icon,vertical?0:-a+iconSize/2+(small?9:13),vertical?-b+iconSize/2+9:0,iconSize,vertical?-4:-3):'';
   lines.forEach((l,j)=>{
    const isKey=i===8&&lines.length===2&&j===0;
    inner+='<g'+(shape==='state'?' class="liveText"':'')+'>'+text(tx,ty+(j-(lines.length-1)/2)*fs*1.02,l,isKey?22:fs,isKey?violet:ink,j==1?.7:0,isKey?"script":"pen")+'</g>';
   });
   return '<g class="step" data-part="'+id+'" transform="translate('+x+' '+y+') rotate('+angle+')">'+
    '<path d="'+d+'" fill="#312748" fill-opacity=".12" transform="translate(2.6 3.5)"/>'+
    '<path class="ring" d="'+d+'" fill="none" stroke="#8358ee" stroke-width="13"/>'+
    '<path d="'+d+'" fill="'+palette[kind]+'" stroke="none" transform="translate(1.3 -1.1)"/>'+
    '<path d="'+d+'" fill="url(#'+uid+')" stroke="none"/>'+
    '<path class="border" d="'+d+'" fill="none" stroke="'+ink+'" stroke-linejoin="round" stroke-width="'+(small?2.25:2.85)+'"/>'+
    '<path d="'+d+'" fill="none" stroke="'+ink+'" stroke-width=".95" opacity=".57" stroke-linejoin="round" transform="translate(1.4 -.7) rotate(-.55)"/>'+inner+'</g>';
 }
 // Horizontal chalkboard layouts.
 function joinTail(keys,toX,toY){
   // A common vertical line carries the chosen result down to END.
   const x=401;
   for(let key of keys){
     const n=nodes[key],p=side(n,'r',6);
     const d='M'+p.join(' ')+' Q'+x+' '+p[1]+' '+x+' '+(p[1]+12)+' L'+x+' '+(toY-23)+' Q'+x+' '+toY+' '+(x-20)+' '+toY+' L'+toX+' '+toY;
     paths.push('<g data-from="'+key+'" data-to="end" class="wire">'+path(d,'currentColor',2.5)+arrowTip(toX,toY,-1,0,"currentColor",.77)+'</g>');
   }
 }
 if(!small)switch(i){
 case 0:
 height=302;
 term('start',72,133,110,70);add("run",260,133,154,115,"Run test","job","browser",31,-1.7);
 fork("question",490,133,171,142,"Passed?",30);
 add('pass',745,60,178,78,'Log pass','pass','check',29,-1.6);
 add('fail',745,210,178,78,'Flag bug','fail','bug',29,1.1);
 term('end',938,133,89,66);
 across('start run question');
 connect('question','pass','r','l',[610,130,608,61]);connect('question','fail','r','l',[610,137,606,210]);
 connect('pass','end','r','l',[864,61,866,129]);connect('fail','end','r','l',[864,208,854,135]);
 label(585,67,"Yes",green,29,-7);label(584,203,"No",rose,29,5);
 note(170,30,"Node",-8);leader(199,32,232,27,242,64);
 note(385,47,"Edge",5);leader(377,65,356,87,369,121);
 note(499,260,"Decision",4);leader(463,247,448,228,469,205);
 stateNote(244,259,210,'test = "login"');note(57,241,"State",-7,green);leader(87,243,97,257,128,258,green);
 ticks(966,89,12);break;
 case 1:
 height=300;term('start',127,120);add('greet',489,120,181,115,'greet','job','node',32,-1.3);term('end',865,120);across('start greet end');
 note(278,79,"reads tester",-4);note(679,76,"adds greeting",3);
 stateNote(488,242,303,'tester = "Pramod"');leader(488,187,486,196,488,207,green);
 note(755,231,"shared state",-4,green);leader(693,235,670,239,650,242,green);ticks(916,79);
 break;
 case 2:
 term('start',78,131);add('setup',270,131,148,115,'Set up','job','browser',29,-1.8);
 add('execute',497,131,151,115,'Execute','job','play',29,1.4);add('teardown',727,131,158,115,'Clean up','job','check',29,-.6);term('end',925,131);
 across("start setup execute teardown end");
 note(275,35,"1. setup");note(491,35,"2. execute",2);note(730,35,"3. teardown",-1);
 stateNote(492,249,310,"test = login");note(228,238,"state grows",3,green);leader(300,236,314,248,326,248,green);
 break;
 case 3:case 8:{
 const ai=i===8;height=ai?393:334;
 const mid=height/2, keys=ai?["product","test","env","flaky"]:["pass","fail","flaky"],read=ai?"classify":"read";
 term('start',71,mid);add(read,249,mid,ai?156:147,115,ai?"Classify":"Read result",ai?"model":"job",ai?"ai":"file",28,-1.8);
 fork('question',465,mid,163,130,ai?'Label?':'Status?',29);term('end',932,mid,92);
 across("start "+read+" question");
 keys.forEach((k,j)=>{
 const yy=(ai?51:56)+j*(ai?97:111);
 add(k,ai?735:751,yy,ai?226:183,ai?77:70,(ai?["product_bug|Review product","test_bug|Fix test","environment|Check server","flaky|Investigate"]:["Log pass","Draft bug","Quarantine"])[j],ai?"job":["pass","fail","job"][j],(ai?["bug","tool","search","loop"]:["check","bug","loop"])[j],ai?24:27,j%2?1:-1.25);
 connect("question",k,'r','l',[590,mid,592,yy]);connect(k,"end");
 if(!ai)label(j===1?621:567,yy-19,["passed","failed","flaky"][j],j===0?green:j===1?rose:violet,24);
 });
 note(248,mid-103,ai?"Model reply":"Test data");leader(318,mid-100,332,mid-80,303,mid-67);
 note(386,mid+113,"Router",1);leader(428,mid+104,446,mid+97,453,mid+68);break;}
 case 4:
 height=320;term("start",75,156);add('run',274,156,151,108,"Run test","job","play",28,-1);
 fork("question",519,156,220,137,"Failed and|tries &lt; 3?",24);add("report",770,156,151,108,"Report","job","file",28,1);term("end",936,156,91);
 across("start run question report end");connect("question","run","t","t",[519,18,270,21]);label(385,16,"Yes · retry",violet,26,-1);label(656,125,"No",green,27,1);stateNote(422,272,251,"attempts = 0");note(722,272,"3 tries at most!",-4);
 break;
 case 5:
 height=352;term("start",75,177);add("list",536,177,181,99,"Results","memory","file",27,-1.8);add("summary",757,177,173,95,"Summary","job","join",27,1.5);term("end",935,177,92);
 ["api","ui","perf"].forEach((k,j)=>{add(k,286,61+116*j,184,70,["API","UI","Performance"][j],"job",["tool","browser","play"][j],25,j===1?1:-1);connect("start",k);connect(k,"list")});
 across("list summary end");note(121,56,"Fan out",-6);note(504,68,"Reducer",-5,green);leader(545,83,567,92,550,116,green);
 note(742,275,"Wait for all three",3);leader(668,259,650,238,694,232);break;
 case 6:
 height=335;term("start",121,92);add("record",486,92,188,102,"Record","job","file",29,-1.5);term("end",854,92);
 across("start record end");add("nightly",292,270,273,76,"Nightly · 3 runs","memory","note",27,-1.1);
 add("smoke",695,270,272,76,"Smoke · 1 run","memory","note",27,1.4);
 connect("record","nightly","b","t",null,"6 7");connect("record","smoke","b","t",null,"6 7");
 note(266,48,"Each call",-5);note(762,178,"Saved by thread ID",3,green);
 break;
 case 7:
 height=314;term("start",64,156,97);add("detect",218,156,130,105,"Detect","job","search",27,-1.2);
 add("ask",403,156,141,106,"Pause","human","pause",28,1);fork("question",600,156,169,126,"Approve?",25);
 add("yes",802,80,163,71,"Set aside","job","file",26,-2);add("no",802,231,163,71,"Keep","job","check",27,1.3);
 term("end",949,156,84,57);across("start detect ask question");
 for(let k of ["yes","no"]){connect("question",k);connect(k,"end")}
 label(679,78,"Yes",green);label(674,226,"No",rose);
 note(338,37,"Ask a human",-4);leader(400,44,429,59,412,90);note(389,266,"Resume on the same thread",2);
 break;
 case 9:
 height=332;term("start",109,110);add("agent",343,110,167,106,"Agent","model","ai",28,-1);fork("question",611,110,210,144,"Tool call?",27);
 add("tools",491,268,209,70,"ToolNode","job","tool",27,1);term("end",875,110);
 across("start agent question end");connect("question","tools","b","r",[611,214,661,267]);connect("tools","agent","l","b",[337,267,343,197]);
 label(781,75,"No · answer",green,26);label(717,228,"Yes · look it up",violet,27);
 note(223,241,"Read the result",-3);leader(284,230,312,219,332,194);break;
 case 10:
 height=368;term("start",66,103,94);add("load",206,103,117,83,"Load","job","",28,-1.6);
 add("compare",397,103,159,87,"Compare","job","search",25,1.1);
 fork("question",600,103,164,126,"Flaky?",26);add("ask",838,103,184,80,"Approve?","human","pause",26,-1);
 fork("notes",838,280,172,118,"Notes?",25);add("explain",598,280,174,78,"Explain","model","ai",26,-1);add("report",346,280,153,80,"Report","job","file",26,-1);term("end",101,280,94);
 across("start load compare question ask",false);connect("ask","notes","b","t");connect("notes","explain","l","r");connect("explain","report","l","r");connect("report","end","l","r");
 connect("question","report","b","t",[597,207,345,170]);connect("notes","report","b","b",[831,371,348,373]);
 label(711,70,"Yes",green);label(455,164,"No",rose);label(720,252,"Yes",green);label(602,342,"No",rose);break;
 case 11:
 height=383;term("start",70,118,92);add("fetch",231,118,137,82,"Fetch","job","file",25,-1);add("analyse",426,118,152,82,"Analyse","model","ai",25,1);
 add("plan",627,118,133,82,"Plan","model","pencil",25,-2);add("review",841,118,155,84,"Review","model","search",25,1.1);
 across("start fetch analyse plan review",false);connect("review","plan","t","t",[839,27,617,26]);label(722,16,"Rewrite once",violet,24,-2);
 add("execute",841,282,165,80,"Execute","job","browser",25,-1);add("triage",575,282,160,81,"Triage","model","ai",25,1.3);
 add("report",332,282,158,81,"Report","job","file",25,-1);term("end",115,282,93);connect("review","execute","b","t");
 connect("execute","triage","l","r");connect("triage","report","l","r");connect("report","end","l","r");connect("execute","report","b","b",[820,381,330,378]);
 label(916,198,"Run",violet,26);label(712,245,"Failed",rose);label(562,341,"No failures",green,25,0);break;
 }
 // Portrait layouts keep type large without horizontal panning.
 if(small){
 const v=(id,x,y,t,k,icon,w=166)=>add(id,x,y,w,57,t,k,icon,23,-.9);
 const d=(id,x,y,t,w=148)=>fork(id,x,y,w,90,t,22);
 switch(i){
 case 0:
 height=495;term("start",210,31);v("run",210,117,"Run test","job","browser",150);d("question",210,235,"Passed?");
 v("pass",98,362,"Log pass","pass","check",151);v("fail",320,362,"Flag bug","fail","bug",151);term("end",210,458);
 across("start run question");for(let k of ["pass","fail"]){connect("question",k,"b","t");connect(k,"end","b","t")}
 label(109,290,"Yes",green);label(315,290,"No",rose);note(60,72,"Node",-3,violet,26);leader(79,87,93,106,126,113);
 note(301,48,"Edge",2,violet,25);leader(280,59,258,79,220,71);note(68,213,"Decision",-4,violet,24);leader(82,232,97,242,127,235);
 add("state",342,188,137,49,'test = "login"',"memory","",19,2,"state");note(344,136,"State",4,green,25);ticks(271,438);
 break;
 case 1:
 height=368;term("start",210,40);v("greet",210,159,"greet","job","node");term("end",210,272);across("start greet end");
 note(108,96,"Read a name",-5,violet,24);note(294,225,"Add greeting",4,violet,23);stateNote(210,337,226,"tester = Pramod");break;
 case 2:height=480;term("start",210,33);v("setup",210,119,"Set up","job","browser");v("execute",210,208,"Execute","job","play");v("teardown",210,299,"Clean up","job","check");term("end",210,385);across("start setup execute teardown end");stateNote(210,445,277,"test = login");break;
 case 3:case 8:{
 const ai=i===8;height=ai?602:530;
 const keys=ai?["product","test","env","flaky"]:["pass","fail","flaky"],read=ai?"classify":"read";
 term("start",111,41);v(read,111,136,ai?"Classify":"Read result",ai?"model":"job",ai?"ai":"file",162);
 d("question",111,251,ai?"Label?":"Status?",144);across("start "+read+" question");
 keys.forEach((k,j)=>{
 const yy=ai?95+j*126:131+j*117;
 v(k,308,yy,(ai?["Check app","Fix test","Check env","Investigate"]:["Log pass","Draft bug","Quarantine"])[j],ai?"job":["pass","fail","job"][j],"",146);
 connect("question",k,"r","l",[220,251,212,yy]);
 label(315,yy-51,(ai?["product_bug","test_bug","environment","flaky"]:["passed","failed","flaky"])[j],violet,23);
 });
 term("end",111,height-59);joinTail(keys,166,height-59);
 note(111,height-128,"One path",-3,violet,25);
 break;}
 case 4:
 height=476;term("start",180,35);v("run",180,118,"Run test","job","play",149);fork("question",180,238,177,111,"Failed and|tries &lt; 3?",21);
 v("report",180,356,"Report","job","file");term("end",180,439);across("start run question report end");connect("question","run","r","r",[400,236,396,116]);label(317,95,"Yes · retry",violet,23);label(138,309,"No",green);break;
 case 5:
 height=458;term("start",210,43);v("list",210,233,"Results","memory","file");v("summary",210,329,"Summary","job","join");term("end",210,418);
 ["api","ui","perf"].forEach((k,j)=>{v(k,77+133*j,133,["API","UI","Perf"][j],"job","",105);connect("start",k,"b","t");connect(k,"list","b","t")});
 across("list summary end");note(69,233,"Reduce",-3,green,21);break;
 case 6:
 height=383;term("start",67,81,85);v("record",213,81,"Record","job","",108);term("end",351,81,77);across("start record end",false);
 v("nightly",104,273,"Nightly · 3 runs","memory","",166);v("smoke",311,273,"Smoke · 1 run","memory","",168);
 connect("record","nightly","b","t",null,"5 7");connect("record","smoke","b","t",null,"5 7");note(209,347,"Saved by thread ID",2,green,25);break;
 case 7:
 height=584;term("start",210,35);v("detect",210,127,"Detect","job","search");v("ask",210,222,"Pause","human","pause");d("question",210,339,"Approve?");
 v("yes",98,454,"Set aside","job","file",150);v("no",315,454,"Keep","job","check",148);term("end",210,548);across("start detect ask question");
 for(const k of ["yes","no"]){connect("question",k,"b","t");connect(k,"end","b","t")}
 label(92,390,"Yes",green);label(319,390,"No",rose);note(343,175,"Ask first",-4,violet,24);leader(340,190,332,217,307,218);break;
 case 9:
 height=435;term("start",136,40);v("agent",136,142,"Agent","model","ai",138);d("question",136,272,"Tool call?");
 v("tools",337,210,"ToolNode","job","",134);term("end",136,395);across("start agent question end");
 connect("question","tools","r","b",[276,271,338,321]);connect("tools","agent","t","r",[337,125,277,141]);label(291,323,"Yes",violet);label(91,346,"No",green);
 note(305,83,"Read result",3,violet,23);break;
 case 10:
 height=597;term("start",57,53,79);v("load",182,53,"Load","job","",89);v("compare",330,53,"Compare","job","",128);
 d("question",323,171,"Flaky?",141);v("ask",323,278,"Approve?","human","",140);
 d("notes",323,381,"Notes?",145);v("explain",323,489,"Explain","model","ai",144);
 v("report",98,489,"Report","job","file",135);term("end",98,564);across("start load compare",false);
 across("compare question ask notes explain");connect("explain","report","l","r");connect("report","end","b","t");
 connect("question","report","l","t",[70,172,98,184]);connect("notes","report","l","t",[192,379,98,404]);
 label(371,229,"Yes",green,22);label(157,152,"No",rose,24);label(368,440,"Yes",green,22);label(196,362,"No",rose,24);break;
 case 11:
 height=524;term("start",107,39);v("fetch",107,125,"Fetch","job","file",150);v("analyse",107,216,"Analyse","model","ai",150);v("plan",107,310,"Plan","model","pencil",150);
 v("review",107,427,"Review","model","search",150);v("execute",306,427,"Execute","job","browser",144);v("triage",306,249,"Triage","model","ai",142);v("report",306,132,"Report","job","file",142);term("end",306,42);
 across("start fetch analyse plan review");connect("review","plan","l","l",[0,426,0,313]);connect("review","execute");
 connect("execute","triage","t","b");connect("triage","report","t","b");connect("report","end","t","b");connect("execute","report","r","r",[418,422,419,133]);
 label(61,371,"Fix",violet,21);label(267,333,"Fail",rose,21);label(362,191,"Pass",green,21);note(199,489,"One rewrite at most",1,violet,24);break;
 }
 }
 let def='<defs><pattern id="'+uid+'" patternUnits="userSpaceOnUse" width="8" height="9" patternTransform="rotate(29)"><path d="M1 0l.1 9m5-9-.2 9" stroke="#fff" opacity=".28" stroke-width="1.15"/></pattern></defs>';
 return '<svg viewBox="0 0 '+width+' '+height+'" class="map '+(small?'portrait':'landscape')+'" role="img" aria-label="'+esc(lessons[i].alt)+'">'+def+paths.join('')+Object.values(nodes).map(renderNode).join("")+extras.join('')+'</svg>';
}
