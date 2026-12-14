// Ink drawings use a 48-unit grid. Text stays selectable and scales with the diagram.
const marks = {
 gift:'<path fill="#fff8cc" d="M6 20h36v23H6z"/><path fill="#ffacb3" d="M4 13h40v9H4zm16 0h8v30h-8z"/><path fill="#ffacb3" d="M24 13C0 16 10 -10 24 13 37 -8 49 16 24 13Z"/>',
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
 let uid='w'+i+'x'+demo+(small?'m':'d');
 const text=(x,y,t,fs=28,c=ink,r=0,cl="pen")=>'<text class="'+cl+'" fill="'+c+'" font-size="'+fs+'" text-anchor="middle" transform="translate('+x+' '+y+') rotate('+r+')" y="'+(fs*.32)+'">'+t+'</text>';
 const path=(d,c=ink,k=2.8,dash='')=>'<path d="'+d+'" fill="none" stroke="'+c+'" stroke-width="'+k+'" stroke-linecap="round" stroke-linejoin="round" '+(dash?'stroke-dasharray="'+dash+'"':'')+'/>';
 function arrowTip(x,y,dx,dy,c=ink,size=1){
   let rot=Math.atan2(dy,dx)*180/Math.PI;
   return '<g transform="translate('+x+' '+y+') rotate('+rot+') scale('+size+')">'+path("M-14 -7 Q-6 -2 0 0 Q-6 3 -13 8",c,3.1)+'</g>';
 }
 // Notes and thin pointers are annotations, separate from graph edges.
 function note(x,y,t,rot=-4,c=violet,size=30){extras.push(text(x,y,esc(t),size,c,rot,"script"))}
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
    const isKey=false;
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
const three=traces[i][demo][3],count=three.length;
height=small?count*126+24:276;
const isSet=i===15&&demo===1;
if(isSet){
 height=small?410:318;
 let x=small?210:341,y=small?154:167,r=small?107:126,gap=small?68:83;
 const ring=(j,cx,col)=>'<g class="step" data-part="part'+j+'"><ellipse class="ring" cx="'+cx+'" cy="'+y+'" rx="'+(r+5)+'" ry="'+(r+3)+'" stroke="#8560df" fill="none" stroke-width="11"/><ellipse class="border" cx="'+cx+'" cy="'+y+'" rx="'+r+'" ry="'+(r-3)+'" fill="'+col+'" fill-opacity=".60" stroke="#242437" stroke-width="3" transform="rotate(-4 '+cx+' '+y+')"/></g>';
 paths.push(ring(0,x-gap,"#96c8ff"),ring(1,x+gap,"#ffe282"));
 note(x-gap-35,21,"A · Yesterday",-2,violet,25);note(x+gap+34,21,"B · Today",2,green,25);
 for(let [dx,dy,v] of [[-1.7,-.38,1],[-1.7,.38,2],[0,0,3],[1.7,-.38,4],[1.7,.38,5]])extras.push(text(x+dx*gap,y+dy*r,v,38));
 add("part2",small?210:789,small?337:153,small?242:279,76,"A &amp; B = {3}","pass","join",30,-1);
 if(!small){leader(366,165,515,112,635,151);note(783,230,"Shared failures",-3,green,28)}
 else leader(210,180,210,251,210,289);
}else{
 const w=count===4?191:249;
 three.forEach(([cap,value,kind,mark],j)=>{
 const x=small?210:count===4?127+j*249:159+j*341, y=small?57+j*126:143;
 const longest=Math.max(...value.split('|').map(x=>x.length));
 const fs=Math.min(small?24:count===4?26:30,(small?205:w-14)/(Math.max(1,longest)*.51));
 add('part'+j,x,y,small?262:w,small?80:129,esc(value),kind,mark,fs,j%2?1.4:-1.3);
 if(small){note(40,y,String(j+1),-4,violet,27)}
 else {note(x,36,cap,j%2?2:-3,j===count-1?green:violet,count===4?28:31);if(!j)leader(x-75,43,x-108,45,x-92,72)}
 });
 across(three.map((_,j)=>'part'+j).join(' '));
 if(!small){note(500,248,traces[i][demo][2],-1,green,28);ticks(970,82,10)}
}

 let def='<defs><pattern id="'+uid+'" patternUnits="userSpaceOnUse" width="8" height="9" patternTransform="rotate(29)"><path d="M1 0l.1 9m5-9-.2 9" stroke="#fff" opacity=".28" stroke-width="1.15"/></pattern></defs>';
 return '<svg viewBox="0 0 '+width+' '+height+'" class="map '+(small?'portrait':'landscape')+'" role="img" aria-label="'+esc(three.map(a=>a[0]+' '+a[1].replaceAll('|',', ')).join(' → '))+'">'+def+paths.join('')+Object.values(nodes).map(renderNode).join("")+extras.join('')+'</svg>';
}
