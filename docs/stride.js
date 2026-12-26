'use strict';
const $=id=>document.getElementById(id);
const mixed=document.body.dataset.puzzle==='order';
const fmt=x=>x.toLocaleString('en-US',{maximumFractionDigits:0});
function mm(x){
  if(Math.abs(x)<1e-10)return '0 mm';
  if(Math.abs(x)<.001)return Number(x.toPrecision(4))+' mm';
  return Number(x.toFixed(7))+' mm';
}
const clip=x=>Math.min(1,Math.max(0,x)),smooth=x=>x*x*(3-2*x);
const mobile={H:'#264951',A:'#f6b640',B:'#e24931',head:'#218d78',X:'#1ba4a6',Y:'#3271a4'};
function plan(k,slack,word=''){
  const stops=[12],c=slack?.30:0;
  for(let i=1;i<=k;i++){
    const x=stops[i-1];
    if(word){
      const j=Math.floor(4*x),t=4*x-j;
      const y=word[i-1]==='L'?x/8:slack?(j*j+t*(2*j+1))/384:x*x/24;
      stops.push(y+c);continue;
    }
    const y=x<=1?0:x<=4?(x-1)/3:x<=8?1+.75*(x-4):Math.min(8,x-4);
    stops.push(slack?+(y+c).toFixed(10):i<3?[12,8,4][i]:2**(9-i*i));
  }
  const q=stops[k],d=q+2*c,pairs=Math.ceil(96/d),begin=k+2,free=begin+2*pairs,end=free+k+2;
  return {k,slack,c,stops,q,d,pairs,begin,free,end,word};
}
function pose(P,time){
  const {k,c,q,d,begin,free}=P;
  const leg=(start,len=1)=>smooth(clip((time-start)/len));
  const setup=leg(begin-1),t=Math.max(0,Math.min(free-begin,time-begin));
  const pair=Math.floor(t/2),part=t-2*pair;
  const low=Math.min(96,d*pair),high=Math.min(96,d*(pair+1));
  const unseat=leg(free-.58,.58),remove=leg(free);
  const a0=Math.min(96,low+c)*setup;
  const a=a0+(Math.min(96,high+c)-a0)*smooth(clip((part-1)/(pair===P.pairs-1?.42:1)));
  const b=low+(high-low)*smooth(clip(part));
  const y=-8+(8+q)*setup;
  const shifts={H:[0,0,0]};
  if(time<free)shifts.A=[a,y+unseat*128,0];
  if(time<free+1)shifts.B=[b+remove*126,0,0];
  for(let i=0;i<=k;i++){
    const j=k-i,start=free+1+j,initial=i?-8:-6;
    if(time>=start+1)continue;
    const u=initial+(P.stops[i]-initial)*leg(i)-leg(start)*160;
    shifts['Q'+i]=[j%2?u:0,j%2?0:u,-12*(1+j)];
  }
  return {a,b,y,unseat,remove,shifts};
}
function move(P,i,rev){
  const {k,stops,begin,free}=P;
  const letter=j=>j===k?'head':(k-j)%2?'X':'Y';
  const name=j=>P.word?'Q'+j+' ('+letter(j)+'-'+('L'+P.word)[j]+')':j===k?'the head':'Q'+j+' ('+letter(j)+')';
  if(i<=0||i>P.end)return ['H',rev?'Assembled':'All parts separated'];
  if(i<begin){
    const j=i-1;
    return [letter(j),(rev?'Return ':'Set ')+name(j)+' to '+mm(rev?(j?-8:-6):stops[j])];
  }
  if(i===begin)return ['A',rev?'Bring A back to the stop':'Slide A across to the two stops'];
  if(i<free){
    const id=(i-begin)%2?'B':'A',at=pose(P,rev?i-1:i);
    return [id,(rev?'Move ':'Advance ')+id+' to '+mm(id==='A'?at.a:at.b)];
  }
  if(i===free)return ['A',rev?'Insert A around the tooth':'Catch up with A and slide it off the tooth'];
  if(i===free+1)return ['B',rev?'Position B for insertion':'Take B out to the right'];
  const j=k-(i-free-2);
  return [letter(j),(rev?'Insert ':'Withdraw ')+name(j)];
}
let P,t,models={},sign=0,stopAt,lastFrame,request;
const direction=()=>+$('direction').value;
const convert=v=>direction()===1?v:P.end-v;
const view=new View($('model'),draw);
function model(s){
  const data=models[P.slack?'stl':'ideal'];
  if(!data)return;
  const bare=$('decks').checked;
  const offset=s.a*(1-clip(t-P.free));
  const height=bare?70:115+12*P.k;
  const width=bare?120:171;
  view.begin([width+.65*offset,height+.4*offset],[(bare?s.a:6+offset*.49),bare?-14:-2,bare?6:-4-5*P.k]);
  for(const [id,p] of Object.entries(s.shifts)){
    if(id==='H'&&($('case').checked||bare))continue;
    if(bare&&id.startsWith('Q'))continue;
    const j=P.k-Number(id.slice(1));
    const key=id.startsWith('Q')?(j===0?'head':j%2?'X':'Y'):id;
    if(P.word&&id.startsWith('Q')){
      const letter=('L'+P.word)[P.k-j];
      view.draw(data[key+'-'+letter],v=>v.map((q,i)=>q+p[i]),j===P.k?'#466069':letter==='L'?'#21af9f':'#e79a3d');
    }else view.draw(data[key],v=>v.map((q,i)=>q+p[i]),mobile[key]);
  }
  view.end();
}
function detail(s){
  const {a,b,y}=s, unit=15.5,L=62,Y=71;
  const bend=Y-y*unit,start=bend-10*unit,x=L+(4+P.c)*unit;
  // A is fixed in X in this view. The camera follows the tooth in Y.
  $('slot').setAttribute('d','M'+(L-P.c*unit)+' '+start+'H'+x+'V'+bend+'l400 400H'+(L-P.c*unit)+'Z');
  $('tooth').setAttribute('transform','translate('+(L+(b-a)*unit)+' '+Y+')');
  const w=Math.max(y,0)+2*P.c;
  const u=Math.max(0,Math.min(w,b-a+P.c)),v=Math.max(0,w-u);
  $('freeA').textContent='A can gain '+mm(u);
  $('freeB').textContent='B can gain '+mm(v);
  $('space').children[0].style.width=(w?94*u/w:47)+'%';
  $('space').children[2].style.width=(w?94*v/w:47)+'%';
  $('space').style.visibility=w?'visible':'hidden';
  $('step-size').textContent='Stride '+mm(P.d);
  $('rule').textContent=t>=P.free-.58?'Last contact shown. The tooth is leaving the slot.':
    t<P.begin?'Set the stops, then shift A across. The latch holds B at home.':
    'The bar expands the free space on the two sides of the tooth.';
}
function draw(){
  if(!P)return;
  const s=pose(P,t),rev=(sign||direction())===-1;
  model(s);detail(s);
  const [color,text]=move(P,rev?Math.ceil(t):Math.floor(t)+1,rev);
  const id=mixed&&text.match(/Q(\d+)/);
  $('dot').style.background=id?(+id[1]===0?'#466069':P.word[+id[1]-1]==='L'?'#21af9f':'#e79a3d'):mobile[color];
  $('action').textContent=text;
  $('now').textContent=fmt(Math.floor(convert(t)));
  $('total').textContent='of '+fmt(P.end)+' steps';
  $('time').max=P.end;$('time').value=Math.round(convert(t));
  $('prev').disabled=$('first').disabled=convert(t)===0;
  $('next').disabled=$('last').disabled=convert(t)===P.end;
  $('play').textContent=sign?'Pause':convert(t)===P.end?'Replay':'Play';
  const dot=$('point');
  if(dot){
    const x=+dot.dataset.unit;
    dot.setAttribute('cx',46+x*s.a);dot.setAttribute('cy',308-x*s.b);
    dot.style.visibility=t>=P.begin&&t<=P.free-.58&&s.b*x<=264.01?'visible':'hidden';
  }
}
function graph(){
  const {d,c,pairs}=P;
  const L=$('zoom').checked?Math.min(96,4*d):96;
  const x=264/L,high=Math.min(L,d-c),low=Math.min(L,c);
  const xy=(a,b)=>[46+x*a,308-x*b].join(',');
  const poly=[[0,0],[0,high],[L-high,L],[L,L],[L,L-low],[low,0]].map(e=>xy(...e)).join(' ');
  let path='';
  if(L/d<=180){
    let a=c,b=0;
    for(let i=1;i<=Math.ceil(L/d);i++){
      const end=Math.min(L,i*d),next=Math.min(L,end+c);
      path+='<path d="M'+xy(a,b)+'V'+(308-x*end)+'" stroke="#cf462a"/>'+
        '<path d="M'+xy(a,end)+'H'+(46+x*next)+'" stroke="#bb7700"/>';
      b=end;a=next;
    }
  }else{
    path='<path d="M46 308L310 44" stroke="#097769" stroke-width="4"/>';
  }
  const full=mm(L);
  $('stair').querySelector('svg').innerHTML=
  '<rect x="46" y="44" width="264" height="264" fill="#f3f0e5"/>'+
  '<polygon points="'+poly+'" fill="#abd8ca"/><path d="M46 44V308H310" fill="none" stroke="#435e60"/>'+
  '<g fill="none" stroke-width="'+(L/d>=40?1:2.7)+'">'+path+'</g>'+
  '<path d="M46 308L310 44" stroke="#18383c" stroke-dasharray="4 5" fill="none"/>'+
  '<circle id="point" data-unit="'+x+'" r="5" stroke="white" stroke-width="1.5" fill="#18383c"/>'+
  '<g fill="#18383c"><text x="44" y="31">B ↑</text><text x="314" y="312">A →</text><text x="29" y="321">0</text>'+
  '<text x="54" y="60">'+full+'</text><text x="310" y="331" text-anchor="end">'+full+'</text></g>';
  $('interpret').textContent='At '+mm(d)+' per stride the full trip takes '+fmt(pairs)+' pairs of turns.'+
    (L/d>180?' Magnify the first four to separate the steps.':'');
}
function compare(){
  const k=+$('depth').value,I=plan(k,false),C=plan(k,true);
  $('ideal-trips').textContent=fmt(I.pairs)+' pairs';
  $('ideal-note').textContent='Ideal fit · '+mm(I.d)+' per stride';
  $('loose-trips').textContent=fmt(C.pairs)+' pairs';
  $('loose-note').textContent='STL clearance · '+mm(C.d)+' per stride';
}
function select(initial=false){
  const k=+$('k').value;
  P=plan(k,$('fit').value==='stl',mixed?order:'');
  $('pieces').textContent=k+4+' pieces · '+fmt(P.pairs)+' pairs';
  $('xform').innerHTML='<b class="small">Cam limits</b> '+P.stops.map(x=>'<span>'+mm(x)+'</span>').join(' → ');
  $('xdesc').textContent=(P.slack?'The tooth adds 0.60 mm of room. ':'The head limits the stride. ')+
    'One feasible route is shown. Counts include separation. '+(P.slack?'Meshes come from the STL files.':'The curved tip is approximated by straight segments for display.');
  $('zoom').checked=P.pairs>48;
  for(const row of document.querySelectorAll('tr[data-k]'))row.classList.toggle('selected',+row.dataset.k===k);
  if(mixed)updateOrder(P);
  else if(!initial){$('depth').value=k;compare();}
  graph();
  seek(direction()===-1?P.end:P.begin);
}
function seek(v){
  cancelAnimationFrame(request);sign=0;t=Math.min(P.end,Math.max(0,v));draw();
}
function frame(now){
  const dt=Math.max(0,Math.min(.1,(now-lastFrame)/1000));
  lastFrame=now;
  t+=dt*sign*Number($('speed').value);
  if((t-stopAt)*sign>=0)return seek(stopAt);
  draw();request=requestAnimationFrame(frame);
}
function run(v){
  if(v===t)return;
  cancelAnimationFrame(request);
  stopAt=v;sign=Math.sign(v-t);lastFrame=performance.now();request=requestAnimationFrame(frame);
}
$('k').onchange=$('fit').onchange=()=>select();
$('direction').onchange=$('first').onclick=()=>seek(convert(0));
$('last').onclick=()=>seek(convert(P.end));
$('home').onclick=()=>seek(0);
$('advance').onclick=()=>seek(P.begin);
$('release').onclick=()=>seek(P.free-2);
$('apart').onclick=()=>seek(P.end);
$('next').onclick=()=>run(convert(Math.min(P.end,Math.floor(convert(t))+1)));
$('prev').onclick=()=>run(convert(Math.max(0,Math.ceil(convert(t))-1)));
$('time').oninput=e=>seek(convert(+e.target.value));
$('play').onclick=()=>{
  if(sign)return seek(t);
  if(convert(t)===P.end)seek(convert(0));
  run(convert(P.end));
};
$('case').onchange=$('decks').onchange=draw;
$('reset').onclick=()=>{view.reset();$('decks').checked=false;draw();};
if(!mixed)$('depth').onchange=compare;
$('zoom').onchange=()=>{graph();draw();};
if(!mixed)$('gaps').innerHTML=Array.from({length:6},(_,k)=>{
  const d=k?plan(k,false).d:12;
  return '<tr data-k="'+k+'"><td>'+k+'</td><td>'+mm(d)+'</td><td>'+mm(24/2**(2**k))+'</td></tr>';
}).join('');
const url=new URLSearchParams(location.search);
if(['1','2','3','4','5'].includes(url.get('k')))$('k').value=url.get('k');
if(url.get('fit')==='stl')$('fit').value='stl';
if(mixed)configureOrder(url);
select(true);if(!mixed)compare();
async function loadMeshes(){
  const response=await fetch('stride.json');
  if(!response.ok)throw Error('Missing display meshes');
  const ideal=await response.json();
  if(mixed){
    const cams=await fetch('order.json');
    if(!cams.ok)throw Error('Missing order.json');
    Object.assign(ideal,await cams.json());
  }
  models.ideal=ideal;draw();
  const maps={
    H:([x,y,z])=>[46-z,y-51,x-10.5],
    A:([x,y,z])=>[x-36,y-36,z],
    B:([x,y,z])=>[26-z,y-25,x+2],
    head:([x,y,z])=>[x-22,z-20,24-y],
    X:([x,y,z])=>[z-20,y-22,19-x],
    Y:([x,y,z])=>[x-22,z-20,19-y]
  };
  if(mixed){
    for(const key of ['head','X','Y']){
      for(const ch of 'LP')maps[key+'-'+ch]=maps[key];
      delete maps[key];
    }
  }
  const names=Object.keys(maps);
  models.stl=Object.fromEntries(await Promise.all(names.map(async key=>[
    key,await stl('files/'+(key.includes('-')?'order-':'stride-')+(key==='H'?'case':key)+'.stl',maps[key])
  ])));
  draw();
}
loadMeshes().catch(e=>{$('xdesc').textContent='Unable to load the 3D meshes. Open this page over HTTP.';console.error(e);});
