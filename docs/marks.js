'use strict';
// The mesh contains the recesses. A contrasting rub of paint fills them
// almost flush so the ticks remain visible from the side at small sizes.
function inkEnds(mesh, w, stand){
  const faces=[];
  for(const tri of mesh.triangles){
    const pts=tri.map(i=>mesh.pts[i]);
    for(const axis of stand?[0,1]:[1]){
      const wall=Math.sign(pts[0][axis]);
      if(!wall||!pts.every(q=>Math.abs(q[axis]-wall*(w-.6))<.0001))continue;
      faces.push(pts.map(q=>{
        const p=q.slice();p[axis]=wall*(w-.02);return p;
      }));
    }
  }
  mesh.ink=solid(faces);
  return mesh;
}
function markedDraw(mesh,transform,i){
  view.draw(mesh,transform,colors[i]);
  if(mesh.ink)view.draw(mesh.ink,transform,[2,3,4].includes(i)?'#0d202b':'#fffce7');
}
function example(){
  $('n').value=4;$('m').value=3;$('direction').value=1;
  init();go(12);
  $('motion').scrollIntoView();
}
