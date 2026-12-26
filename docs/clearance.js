'use strict';
const $=id=>document.getElementById(id);
function count(){
  const n=+$('n').value,K=2**n,gap=48/(K-1);
  $('pieces').textContent=n;
  $('visits').textContent='At least '+K.toLocaleString('en-US')+' positions on one slider for 2^'+n*n+' arrangements.';
  const roundUp=x=>{
    const unit=10**(3-Math.floor(Math.log10(x)));
    return Math.ceil(x*unit)/unit;
  };
  $('min').textContent=gap>=.01?roundUp(gap)+' mm':roundUp(gap*1000)+' μm';
  $('sample').textContent='The most even spacing gives the largest possible minimum gap.'+
    (K>256?' The ticks merge at this scale.':'')+' At 6 mm per gap, that slider would need '+(6*(K-1)).toLocaleString('en-US')+' mm of travel.';
  const path=K<=256?Array.from({length:K},(_,i)=>'M'+(15+408*i/(K-1))+' 14v41').join(''):'';
  $('ticks').innerHTML='<path d="M15 68H423M15 62v12M423 62v12" fill="none" stroke="#688480"/>'+
    (path?'<path d="'+path+'" stroke="#086762" stroke-width="2"/>':'<rect x="15" y="14" width="408" height="41" fill="#086762"/>')+
    '<text text-anchor="middle" x="219" y="97" font-size="16" fill="#23434a">48 mm</text>';
}
$('n').oninput=count;count();
// At exact batch boundaries use D=5R and epsilon=8 for disks of radius 12.
const D=60,eps=8,R=12,threshold=1e-7;
const start=[[66,155],[105,122],[243,66],[287,70],[425,188],[470,160],[440,229],[426,128]];
function close(a,b){
  return Math.max(...a.map((v,i)=>Math.abs(v-b[i])))<=D+threshold;
}
function graph(p){
  const found=new Set(),groups=[],edges=[];
  for(let i=0;i<p.length;i++){
    if(found.has(i))continue;
    const queue=[i];found.add(i);
    for(const j of queue){
      for(let k=0;k<p.length;k++)if(!found.has(k)&&close(p[j],p[k])){
        found.add(k);queue.push(k);edges.push([j,k]);
      }
    }
    groups.push(queue);
  }
  return {groups,edges};
}
function hit(a,b,delta){
  let low=0,high=1;
  for(let j=0;j<a.length;j++){
    const d=b[j]-a[j],w=delta[j];
    if(!w){if(Math.abs(d)>D)return Infinity;continue;}
    const x=(d-D)/w,y=(d+D)/w;
    low=Math.max(low,Math.min(x,y));high=Math.min(high,Math.max(x,y));
  }
  return low<=high?low:Infinity;
}
const frames=[{p:start}],joins=[];
for(let iter=0;iter<start.length;iter++){
  const p=frames.at(-1).p,g=graph(p).groups[1];
  if(!g)break;
  const delta=p[0].map((x,j)=>x-p[g[0]][j]);
  let fraction=1;
  for(const i of g)for(let j=0;j<p.length;j++)if(!g.includes(j))fraction=Math.min(fraction,hit(p[i],p[j],delta));
  const n=Math.ceil(Math.hypot(...delta)*fraction*4/eps);
  for(let step=1;step<=n;step++)for(const i of g){
    const q=frames.at(-1).p.slice();
    q[i]=p[i].map((v,j)=>v+delta[j]*step*fraction/n);
    frames.push({p:q,i});
  }
  joins.push(frames.length-1);
}
let current=0,playing=false,request,last,progress;
const paint=['#123035','#ffcf69','#52c6ac','#52c6ac','#f5825f','#f5825f','#f5825f','#f5825f'];
function draw(){
  const {p}=frames[current],{groups,edges}=graph(p),next=frames[current+1]?.i;
  $('time').value=current;
  $('groups').textContent=groups.length+(groups.length===1?' group':' groups');
  $('status').textContent='Move '+current+' / '+(frames.length-1);
  $('drawing').innerHTML=edges.map(([a,b])=>'<path d="M'+p[a].join(' ')+'L'+p[b].join(' ')+'" stroke="#c1dfd7" stroke-width="2"/>').join('')+
    p.map(([x,y],i)=>'<g transform="translate('+x+' '+y+')">'+
      (next===i?'<circle r="19" fill="none" stroke="#ffc35c" stroke-width="2.5"/>':'')+
      '<circle r="12" fill="'+paint[i]+'" stroke="#f8f6e8" stroke-width="1.25"/>'+
      (!i?'<path d="M-5 0H5M0 -5V5" stroke="white" stroke-width="2"/><text text-anchor="middle" y="33" fill="white" font-size="16">Fixed</text>':'')+'</g>').join('');
  $('first').disabled=$('prev').disabled=!current;
  $('join').disabled=$('next').disabled=current===frames.length-1;
  $('play').textContent=playing?'Pause':current===frames.length-1?'Replay':'Play';
}
function seek(v){
  cancelAnimationFrame(request);playing=false;
  current=Math.max(0,Math.min(frames.length-1,v));draw();
}
function frame(t){
  progress+=Math.min(.1,(t-last)/1000)*49;last=t;
  current=Math.floor(progress);
  if(current>=frames.length-1)return seek(frames.length-1);
  draw();request=requestAnimationFrame(frame);
}
$('time').max=frames.length-1;
$('time').oninput=e=>seek(+e.target.value);
$('first').onclick=()=>seek(0);
$('prev').onclick=()=>seek(current-1);
$('next').onclick=()=>seek(current+1);
$('join').onclick=()=>seek(joins.find(t=>t>current)??frames.length-1);
$('play').onclick=()=>{
  if(playing)return seek(current);
  if(current===frames.length-1)seek(0);
  playing=true;last=performance.now();progress=current;request=requestAnimationFrame(frame);
};
draw();
