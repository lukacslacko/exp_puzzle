'use strict';
// Indices are zero based in the viewer. Plate 0 is free between two ends.
let band;
const sizes={
  113:{span:113,name:'bands-small',length:25,limits:[[-18,-6],[0,12],[-18,18]]},
  245:{span:245,name:'bands',length:56,limits:[[-40,-28],[-22,-10],[-4,32],[-49.5,49.5]]}
};
{
  const args=new URLSearchParams(location.search);
  const plates=+args.get('n'),size=+args.get('span');
  if(size===245||!size&&plates===4)document.getElementById('m').value=245;
  if([2,3,4].includes(plates))document.getElementById('n').value=plates;
}
function selectBand(){
  const data=sizes[+$('m').value],short=data.span===113;
  $('n').options[2].disabled=short;
  if(short&&+$('n').value>3)$('n').value=3;
  return data;
}
const lastStation=i=>i===0?1:2**(2*i-1)+1;
const spacing=i=>(band.limits[i][1]-band.limits[i][0])/lastStation(i);
const bandOffset=(i,q)=>band.limits[i][0]+spacing(i)*q;
function bandSchedule(n){
  const pos=Array(n).fill(0),out=[{p:[...pos]}];
  out.top=[];
  function append(i,t){
    if(i===n-1)out.top.push(out.length);
    pos[i]=t;
    out.push({i,t,p:[...pos]});
  }
  function visit(i,t){
    if(pos[i]===t)return;
    const d=Math.sign(t-pos[i]);
    while(pos[i]!==t){
      const j=Math.min(pos[i],pos[i]+d);
      if(i)visit(i-1,j%2?0:lastStation(i-1));
      append(i,pos[i]+d);
    }
  }
  visit(n-1,lastStation(n-1));
  out.pop();out.top.pop();
  for(let i=n-1;i>=0;i--)append(i,Infinity);
  return out;
}
function showBand(){
  $('pack').href='files/'+band.name+'.zip';
  $('pack').textContent=band.span+' mm ZIP ↓';
  $('jump').max=steps.length-1;
  $('jump').onchange=()=>{
    if($('jump').value!=='')go(pointOnPath(Math.max(0,Math.min(steps.length-1,Math.round(+$('jump').value)))));
  };
  $('jump').onkeydown=e=>{if(e.key==='Enter')$('jump').blur();};
  $('top').onclick=()=>{
    const k=nextTop();
    if(k!==undefined)go(k);
  };
  $('levels').value=n-1;growth();
  $('which').innerHTML='<option value="0">All tracks</option>'+band.limits.slice(1).map((_,i)=>
    '<option value="'+(i+1)+'">'+lastStation(i+1)+' sections</option>').join('');
  $('which').onchange=render;
}
function nextTop(){
  if(direction()===1)return steps.top.find(t=>t>at);
  const t=steps.top.slice().reverse().find(t=>t-1<at);
  return t===undefined?undefined:t-1;
}
function updateSize(progress){
  if(document.activeElement!==$('jump'))$('jump').value=Math.floor(progress);
  const next=nextTop();
  $('top').disabled=next===undefined;
  $('top').textContent=next===undefined?'No more top moves':'Top plate → step '+pointOnPath(next).toLocaleString('en-US');
}
// Overlay pin positions from successive layers on ONE copy of the plate.
// In these coordinates u=-Y is horizontal and v=-X runs up the page.
function diagram(p){
  const only=+$('which').value;
  const l=band.length, R=band.limits, x0=only?R[only-1][0]:R[0][0],x1=only?R[only-1][1]:R.at(-2)[1];
  const y0=only?R[only][0]:Math.min(...R.slice(1).flat()),y1=only?R[only][1]:l;
  const dx=x1-x0,dy=y1-y0,s=220/Math.max(dx,dy),h=s*dy+26,w=s*dx+26;
  const pt=(u,v)=>[13+s*(u-x0),13+s*(y1-v)];
  let paths='',markers='',labels='';
  for(let i=1;i<R.length;i++){
    const [a,b]=R[i-1],[lo,hi]=R[i];
    const m=lastStation(i),active=i<n&&bandOffset(i,p[i])<=l;
    const ink=active?colors[i+1]:'#c5ceca';
    const u=i<n?bandOffset(i-1,p[i-1]):Infinity,v=i<n?bandOffset(i,p[i]):Infinity;
    labels+='<div class="legendline"><b style="background:'+ink+'"></b><span>'+m+' sections</span><small>'+
      (i>=n?'Unused':!active?'Removed':'Pin '+i+' in plate '+(i+1))+'</small></div>';
    if(only&&only!==i)continue;
    let d='M'+pt(a,lo);
    for(let j=0;j<m;j++)d+=' H'+pt(j%2?a:b,lo)[0]+' V'+pt(b,bandOffset(i,j+1))[1];
    d+=' V'+(only?4:pt(b,l)[1]);
    const sw=Math.min(s*spacing(i)*.54,10);
    paths+='<path d="'+d+'" stroke="'+ink+'" fill="none" stroke-width="'+sw+'" stroke-linejoin="round"/>';
    if(active&&v<=y1+6/s){
      const [x,y]=pt(u,v);
      markers+='<circle data-pin="'+i+'" cx="'+x+'" cy="'+y+'" r="'+Math.max(3,sw*.58)+'" stroke="white" stroke-width="1.5" fill="'+colors[i]+'"/>';
    }
  }
  $('tracks').innerHTML='<svg role="img" aria-label="Pin paths in displacement coordinates" viewBox="0 0 '+w+' '+h+'">'+paths+markers+'</svg>';
  $('legend').innerHTML=labels;
}
function bandCount(k){
  let r=1n,total=1n+BigInt(k),bottom=1n;
  const factors=[];
  for(let i=1;i<=k;i++){
    const b=1n<<BigInt(2*i-1);
    r=b*r+b+1n;total+=r;bottom*=b;factors.push(b);
  }
  return {total,bottom,factors};
}
function finePitch(i){
  if(i<4)return [0,4,4,3][i];
  return 2**(4-i)/lastStation(i);
}
const fmt=x=>x.toLocaleString('en-US');
const mm=x=>x.toLocaleString('en-US',{maximumSignificantDigits:4})+' mm';
function growth(){
  const k=+$('levels').value,{total,bottom,factors}=bandCount(k);
  $('level').textContent=k;
  $('bits').textContent=(k+1)+' plates + stand · '+fmt(lastStation(k))+' sections on the last track';
  $('required').textContent=fmt(total);
  $('product').textContent=factors.map(fmt).join(' × ');
  $('bottom').textContent=fmt(bottom);
  $('power').textContent=k*k;
  $('pitch').textContent=mm(finePitch(k));
}
document.getElementById('levels').oninput=growth;
// Vertical section through three interior runs, in units of one pitch.
// At the outer ends of the group the ceiling follows the same slope.
function sectionDrawing(){
  const el=id=>document.getElementById(id);
  const a=Number(el('across').value)/100, pitch=finePitch(Number(el('ridge').value));
  const x=210+136*a,penetration=Math.abs(a-Math.round(a))*pitch;
  const roof='M0 0 H420 V132 L346 58 278 126 210 58 142 126 74 58 0 132 Z';
  const base=58+136*3.35/pitch;
  const tip='M'+x+' 58 l-240 240 h480 Z';
  const cut=Math.min(base,260);
  const under='<path d="'+tip+'"/><rect x="0" y="'+cut+'" width="420" height="255"/>';
  el('slice').innerHTML='<defs><clipPath id="upper"><path d="'+roof+'"/></clipPath></defs>'+
    '<path d="'+roof+'" fill="#214951"/><g fill="#eaa836">'+under+'</g>'+
    '<g fill="#c63724" clip-path="url(#upper)">'+under+'</g>'+
    [74,210,346].map(x=>'<path d="M'+x+' 46 V163" stroke="#81cdbd" stroke-width="1.5" stroke-dasharray="4,4"/>').join('')+
    '<circle cx="'+x+'" cy="58" r="4" fill="white" stroke="#16393d" stroke-width="1.4"/>'+
    '<text x="210" y="28" fill="white" font-size="16" text-anchor="middle">Upper plate</text>'+
    '<text x="'+Math.max(85,Math.min(x,335))+'" y="213" fill="#132f35" font-size="16" text-anchor="middle">Pyramid</text>';
  el('separation').textContent=mm(pitch)+' pitch';
  el('contact').classList.toggle('blocked',penetration>0);
  el('contact').textContent=penetration>0?mm(penetration)+' overlap at tip':'Tip just fits';
}
document.getElementById('across').oninput=sectionDrawing;
document.getElementById('ridge').onchange=sectionDrawing;
document.getElementById('centre').onclick=()=>{document.getElementById('across').value=0;sectionDrawing();};
sectionDrawing();
