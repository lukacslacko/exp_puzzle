'use strict';
const names=['Roof','Near wall','Far wall','End stop','First tooth','Second tooth','Third tooth','Peg','Hook lip','Through bar','Overhang','Outer stop'];
let dimensions,boxes;
const builder=new View($('construction'),assemble);
builder.pitch=-.57;builder.yaw=2.28;
function cuboid(d){
  const pts=Array.from({length:8},(_,j)=>d.map((range,i)=>range[(j>>i)&1]));
  const triangles=[];
  for(const [a,b,c,e] of [[0,2,3,1],[4,5,7,6],[1,3,7,5],[0,4,6,2],[0,1,5,4],[2,6,7,3]]){
    triangles.push([a,b,c],[a,c,e]);
  }
  return {pts,triangles};
}
function assemble(){
  if(!boxes)return;
  const n=Number($('quantity').value);
  builder.begin([97,86],[0,22,-4]);
  for(let i=0;i<n;i++)builder.draw(boxes[i],v=>i===n-1?v.map((p,j)=>p+(p===dimensions[i][j][0]?-.006:.006)):v,i===n-1?'#ffb537':['#078a80','#116876','#20a493'][i%3]);
  builder.end();
  $('part-name').textContent=n+' / 12 · '+names[n-1];
  $('dims').textContent=dimensions[n-1].map(([a,b])=>Number((b-a).toFixed(2))).join(' × ')+' mm';
}
$('quantity').oninput=assemble;
$('above').onclick=()=>{builder.reset();builder.pitch=.82;assemble();};
$('below').onclick=()=>{builder.reset();builder.yaw=2.28;builder.pitch=-.82;assemble();};
$('built').onclick=()=>{$('quantity').value=12;assemble();};
fetch('blocks.json').then(r=>r.json()).then(data=>{dimensions=data;boxes=data.map(cuboid);assemble();});
