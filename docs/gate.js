'use strict';
const $=id=>document.getElementById(id);
let parts,step=4,playing=false,previous;
const view=new View($('model'),draw);
const hue={H:'#4e666a',Q0:'#136882',Q1:'#1e9d99',Q2:'#97baa0',A:'#f8b937',B:'#ea5139'};
const clip=x=>Math.min(1,Math.max(0,x));
const leg=(i,x=step)=>clip(x-i+1);
const lift=(u,delay)=> (Math.floor(u/2)+clip(u%2-delay))/16;
function draw(){
  const s=Math.floor(step), t=Math.min(1280,Math.max(0,step-4));
  const z=lift(t,0),b=lift(t,1),x=leg(4)/16;
  const shifts={
    H:[0,0,0], Q0:[0,1.25*leg(1)-110*leg(1289),0],
    Q1:[1.25*leg(2)-50*leg(1288),0,0],Q2:[0,1.0625*leg(3)-50*leg(1287),0],
    A:[x+50*leg(1285),0,z],B:[0,0,b+50*leg(1286)]};
  const only=$('stack').checked;
  view.begin(only?[49,56]:[77,Math.max(74,54+z)],only?[6,0,z+10]:[6,3,5+z*.44]);
  if(parts)for(const [id,p] of Object.entries(parts)){
    if(id==='H'&&$('case').checked||id.startsWith('Q')&&only)continue;
    if(({A:1285,B:1286,Q2:1287,Q1:1288,Q0:1289}[id]||1290)<=s)continue;
    view.draw(p,v=>v.map((q,i)=>q+shifts[id][i]),hue[id]);
  }
  view.end();
  $('time').value=s;$('step').textContent='Step '+s.toLocaleString('en-US')+' of 1,289';
  $('prev').disabled=step===0;$('next').disabled=step===1289;
  $('caption').textContent=s<4?['Set the input slide','Square ½ to get ¼','Square ¼ to get ¹⁄₁₆','Shift A sideways'][s]:
    s<1284?(s%2?'Lift B to catch up':'Lift A by ¹⁄₁₆'):['Withdraw A','Withdraw B','Withdraw the top slide','Withdraw the middle slide','Withdraw the input slide','All pieces separated'][s-1284];
  $('play').textContent=playing?'Pause':step===1289?'Replay':'Play';
  // Coordinates magnified at 160 pixels per unit, with tooth fixed in view.
  const ceiling=46-160*(z-b), corner=288+160*x;
  $('wedge').setAttribute('d','M0 0H310V144H'+(corner-144+ceiling)+' L'+corner+' '+ceiling+'H0Z');
  $('az').textContent='A height '+z.toFixed(4);
  $('bz').textContent='B height '+b.toFixed(4);
  $('status').textContent=step>1284?'The shuttles have cleared the guide. Section at last contact.':
    step<=3?'Both surfaces touch. The tooth is trapped.': 'Available lift for A '+(x-z+b).toFixed(4)+' · B '+(z-b).toFixed(4);
}
function seek(q){playing=false;step=Math.max(0,Math.min(1289,q));draw();}
function frame(t){
  if(!playing)return;
  step+=Math.max(0,Math.min(.1,(t-previous)/1000))*Number($('speed').value);
  previous=t;
  if(step>=1289)return seek(1289);
  draw();requestAnimationFrame(frame);
}
$('play').onclick=()=>{
  if(playing)return seek(step);
  if(step>=1289)step=0;
  playing=true;previous=performance.now();requestAnimationFrame(frame);
};
$('next').onclick=()=>seek(Math.floor(step)+1);
$('prev').onclick=()=>seek(Math.ceil(step)-1);
$('time').oninput=e=>seek(Number(e.target.value));
$('case').onchange=$('stack').onchange=draw;
$('reset').onclick=()=>{view.reset();$('stack').checked=false;draw();};
document.querySelectorAll('[data-go]').forEach(button=>button.onclick=()=>seek(Number(button.dataset.go)));
function growth(){
  const k=Number($('k').value);
  const rows=[];
  for(let i=0;i<=k;i++){
    const power=2**i;
    const den=power>32?'2<sup>'+power+'</sup>':(2**power).toLocaleString('en-US');
    rows.push('<tr><td>'+(i?'Slide '+i:'Input')+'</td><td>1 / '+den+'</td></tr>');
  }
  $('sequence').innerHTML=rows.join('');
  const exp=2**k-1;
  $('lead').innerHTML='<b>≥ '+(exp>32?'2<sup>'+exp+'</sup>':(2**exp).toLocaleString('en-US'))+'</b> steps with '+(k+4)+' pieces';
  $('scale').textContent='At 10 mm per unit, the final allowance is '+(10/2**(exp+1)).toPrecision(3)+' mm.';
}
$('k').onchange=growth;growth();
fetch('gate.json').then(r=>r.json()).then(data=>{parts=data;draw()}).catch(()=>{$('caption').textContent='Could not load the 3D geometry.';});
