'use strict';
// Use one groove at ALL levels, in contrast to the nested tracks.
let band,grid;
const choices={
  157:{name:'selector',span:157,length:36,pitch:3,starts:[-30,-16.5,3]},
  195:{name:'identical',span:195,length:42,pitch:3,starts:[-30,-16.5,3]},
  245:{name:'selector-4',span:245,length:58,pitch:2.75,starts:[-52,-40.25,-23,5.25]}
};
{
  const args=new URLSearchParams(location.search);
  const k=+args.get('k'),span=+args.get('span'),size=+args.get('n');
  if(span===195)document.getElementById('span').value=195;
  if(span===245||!span&&k===4)document.getElementById('span').value=245;
  if([1,2,3,4].includes(k))document.getElementById('m').value=2**k+1;
  if([2,3,4,5].includes(size))document.getElementById('n').value=size;
  else if([1,2,3,4].includes(k))document.getElementById('n').value=k+1;
}
const fmt=x=>x.toLocaleString('en-US');
const lastStation=()=>m;
const spacing=()=>band.pitch;
const bandOffset=(_,q)=>band.start+q*band.pitch;
function selectBand(){
  const data=choices[+$('span').value];
  $('m').options[3].disabled=data.span!==245;
  if(data.span!==245&&+$('m').value===17)$('m').value=9;
  const k=$('m').selectedIndex+1;
  return {...data,k,start:data.starts[k-1]};
}
function showBand(){
  const same=band.span===195;
  $('pack').textContent=same?'One shape ZIP ↓':band.span+' mm ZIP ↓';
  $('base-detail').textContent=same?'Use '+(n+1)+' identical copies. The fixed copy is 42 mm east of centre.':'Use one stand and '+n+' moving plates.';
  $('pack').href='files/'+band.name+'.zip';
  const swatch=['#116a7a','#b94616','#675595','#9e413d'][band.k-1];
  $('spec').textContent=m+' sections · '+band.start+' to '+bandOffset(0,m)+' mm';
  $('spec').style.borderColor=swatch;
  $('match').disabled=n===band.k+1;
  $('match').textContent='Use '+(band.k+1)+' plates';
  $('match').onclick=()=>{$('n').value=band.k+1;init();};
  $('levels').value=band.k;growth();
  $('chosen').src=same?'img/identical-pair.png':'img/selector-'+(band.span===157?'tracks':'four')+'.png';
  $('chosen').alt=same?'Opposite sides of the same copy. Three bent tracks and a red straight socket.':'The selectable grooves of the '+band.span+' mm plate, ordered from left to right';
  $('chosen-caption').textContent=same?'Both faces of one 195 mm plate. Red marks the straight guide. The three bent tracks run from top to bottom.':'Underside of the selected plate. Colour highlights the channel floors. The pin enters at the top of this view.';
  $('setup').textContent=(same?'Use the straight socket first. Then use bent groove '+band.k+' counting from the top.':'Use groove '+band.k+' from the left on every moving plate.')+' Insert to '+bandOffset(0,m)+' mm. Continue the last insertion to '+bandOffset(0,m-1)+' mm.';
  $('origin').textContent=(same?'Measure from the midpoint of the fixed copy’s west edge.':'Measure from the stand centre.')+' Use signed offsets along each plate’s own exit direction. Pin up, mouths first, quarter turn counterclockwise per layer as seen from above.';
  installJumps();
  createMap();
}
function createMap(){
  const r=m+1,size=2*r**(n-1),cols=(n%2?2:1)*r**Math.floor(n/2);
  const rows=size/cols,visits=steps.length-n; // First exit index = total moves - (n-1).
  const first=new Int32Array(size).fill(-1),indices=new Int32Array(visits);
  for(let t=0;t<visits;t++){
    const p=state(t).p;
    let q=0;
    for(let i=p.length-1;i>=1;i--)q=q*r+p[i];
    const code=n%2?q*2+Number(p[0]===m):q+Number(p[0]===m)*size/2;
    if(first[code]!==-1)throw Error('Repeated working position at '+t);
    first[code]=t;indices[t]=code;
  }
  grid={first,indices,visits,cols,rows};
  const canvas=$('grid'),ctx=canvas.getContext('2d');
  const w=Math.max(2,Math.floor(1344/cols)),h=Math.max(2,Math.floor(650/rows));
  canvas.width=w*cols;canvas.height=h*rows;
  const gx=Math.floor(.06*w),gy=Math.floor(.06*h);
  ctx.fillStyle='#fbf9f2';ctx.fillRect(0,0,canvas.width,canvas.height);
  for(let i=0;i<size;i++){
    const ratio=first[i]/visits;
    ctx.fillStyle=first[i]===-1?'#e1e2d9':'rgb('+Math.round(19+16*ratio)+','+
        Math.round(68+120*ratio)+','+Math.round(87+61*ratio)+')';
    ctx.fillRect(i%cols*w+gx,Math.floor(i/cols)*h+gy,w-2*gx,h-2*gy);
  }
  const axes=n%2?['1','2']:['2'];
  if(n>3)axes.push('3');
  const colsLabel=axes.join(', '),rowsLabel=Array.from({length:n},(_,i)=>String(i+1)).filter(x=>!axes.includes(x)).join(', ');
  const label=xs=>xs.includes(',')?'plates '+xs:'plate '+xs;
  $('dimensions').textContent='Columns encode '+label(colsLabel)+'. Rows encode '+label(rowsLabel)+'.';
  $('occupied').textContent=fmt(visits)+' of '+fmt(size)+' combinations';
  $('ratio').textContent=(visits*100/size).toFixed(1)+'%';
  $('space').textContent=n+' plates · '+m+' sections · 2 × '+r+'^'+(n-1)+' possible tuples';
  $('scrub').max=visits-1;
  $('scrub').oninput=e=>go(+e.target.value);
  canvas.onpointerdown=e=>{
    const rect=canvas.getBoundingClientRect();
    const x=Math.floor(cols*(e.clientX-rect.left)/rect.width),y=Math.floor(rows*(e.clientY-rect.top)/rect.height);
    const t=first[x+y*cols];
    if(t>=0)go(t);
    else $('tuple').textContent='This combination is absent from the route.';
  };
}
function mapMarker(index){
  if(!grid)return;
  const {indices,cols,rows,visits}=grid;
  $('scrub').value=Math.min(visits-1,index);
  const marker=$('marker');
  marker.hidden=index>=visits;
  if(index>=visits){$('tuple').textContent='Removal has begun. Drag back to inspect earlier stops.';return;}
  const code=indices[index];
  marker.style.left=100*((code%cols)+.5)/cols+'%';
  marker.style.top=100*(Math.floor(code/cols)+.5)/rows+'%';
  $('tuple').textContent='Disassembly step '+fmt(index)+' · stations ('+state(index).p.join(', ')+')';
}
function growth(){
  const k=+$('levels').value,b=1n<<BigInt(k),r=b+2n;
  let R=1n,F=1n;
  for(let i=1;i<=k;i++){R=b*R+b+1n;F+=R;}
  const boxes=2n*r**BigInt(k);
  const same=band?.span===195;
  const pitch=same?k<=3?3:3/(k*(k-1)*Number(b+1n)):k<=4?2.75:4/(k*(k-1)*Number(b+1n));
  $('pitch-note').textContent=same?'The first three settings use the 195 mm plate. The rest assume the ideal one-shape surface.':'The first four settings use the 245 mm model’s spacing. The rest are projections for the ideal surface.';
  $('level').textContent=k;
  $('required').textContent=fmt(F+BigInt(k));
  $('stops').textContent='2 bottom stops · up to '+fmt(r)+' per upper plate';
  $('power').textContent=k*k;
  $('figures').textContent=(k+2)+' pieces · '+fmt(b+1n)+' sections each';
  $('fraction').textContent=(Number(F)/Number(boxes)*100).toFixed(3)+'%';
  $('fill').style.width=Number(F)/Number(boxes)*100+'%';
  $('pitch').textContent=pitch.toLocaleString('en-US',{maximumSignificantDigits:4})+' mm';
  $('factor').textContent=fmt(b)+' changes of end per interface';
}
document.getElementById('levels').oninput=growth;
function insertFirst(){
  const v=64-(+document.getElementById('feed').value);
  document.getElementById('upper-plan').setAttribute('transform','translate(0 '+(-v)+')');
  document.getElementById('feed-distance').textContent=(v>0?'+':'')+v+' mm north coordinate';
}
document.getElementById('feed').oninput=insertFirst;
insertFirst();
