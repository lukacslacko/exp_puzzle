'use strict';
const shortPlate=document.body.dataset.puzzle==='short';
const returnTick=shortPlate ? .5 : 0;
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
  showEnds(false);view.reset();$('explode').checked=false;
  $('n').value=4;$('m').value=3;$('direction').value=1;
  init();go(12);
  $('motion').scrollIntoView();
}

// The next move depends only on the current plate positions.
// A missing suffix contains Infinity, in the same order as the 3D model.
function placed(p){
  const k=p.findIndex(x=>!Number.isFinite(x));
  return k<0?p.length:k;
}
function readMarks(p,m,opening){
  const k=placed(p),load=!opening&&k<p.length,trace=[];
  if(load&&(!k||p[k-1]===m))return {i:k,to:k===p.length-1?m-1:m,trace};
  let i=k-1,goal=opening||load?m:0;
  if(!goal)while(i>=0&&p[i]===0)i--;
  if(i<0)return {i:-1,trace};
  if(opening&&p[i]===m)return {i,to:Infinity,trace};
  while(i>0){
    const gap=goal>p[i]?Math.floor(p[i]):Math.ceil(p[i])-1;
    const next=goal>p[i]?Math.min(goal,gap+1):Math.max(goal,gap);
    const need=gap%2===0?m:returnTick;
    const ok=p[i-1]===need;
    trace.push({i,goal,gap,need,ok});
    if(ok)return {i,to:opening&&i===k-1&&next===m?Infinity:next,trace};
    i--;goal=need;
  }
  return {i:0,to:opening&&k===1&&goal===m?Infinity:goal,trace};
}

// List one stroke per available direction. Shortening a stroke doesn't
// add a movable plate. Include the intended re-insertion when loading.
function availableSlides(p,m,opening){
  const moves=[],k=placed(p);
  for(let i=0;i<k;i++){
    const above=i+1<k?p[i+1]:0;
    if(above===m||!Number.isInteger(above))continue;
    const limit=above?returnTick:0;
    for(const d of [-1,1]){
      if(d<0?p[i]===limit:p[i]===m)continue;
      const gap=d>0?Math.floor(p[i]):Math.ceil(p[i])-1;
      if(i&&p[i-1]!== (gap%2===0?m:returnTick))continue;
      let to=i?(d<0?Math.max(limit,gap):gap+1):d<0?limit:m;
      if(i===k-1&&to===m&&opening)to=Infinity;
      moves.push({i,to});
    }
    if(i===k-1&&p[i]===m)moves.push({i,to:Infinity});
  }
  if(!opening&&k<p.length&&(!k||p[k-1]===m))
    moves.push({i:k,to:k===p.length-1?m-1:m});
  return moves;
}

// Minimum remaining strokes in each direction, including loose plates.
// At each prefix, low and dot only target the highest plate. home targets
// the whole prefix. repeat is a return starting with every plate at dot.
function remaining(p,m){
  const k=placed(p);
  let low=0,dot=0,home=0,repeat=0,all=0;
  for(let i=0;i<p.length;i++){
    if(i<k){
      function reach(target){
        if(p[i]===target)return 0;
        if(!i)return 1;
        const gaps=Math.ceil(Math.max(p[i],target))-Math.floor(Math.min(p[i],target));
        if(gaps%2)return gaps+dot+(gaps-1)*repeat;
        // A low stop already in place can have different plates below.
        return gaps+low+(p[i-1]===returnTick?dot:repeat)+(gaps-2)*repeat;
      }
      if(p[i]!==0)home=all+reach(0);
      [low,dot]=[reach(returnTick),reach(m)];
    }
    repeat=i?m+(m-1)*repeat:1;
    all+=repeat;
  }
  return {open:k?dot+k-1+Number(p[k-1]===m):0,
          close:k===p.length?home:dot+p.length-k+all-1};
}

// Orthographic views facing the -Y and +X ends. Two plates sharing a
// face point opposite ways. Keep the symbols upright when mirroring.
function endViews(p,m,decision,previous,output=$('end-views')){
  const a=3*m,l=a+9,b=l+a+4,width=4*b+18,h=8*p.length+14;
  const xaxis=i=>9+(i%2?3:1)*b;
  const ink=i=>[1,2,3].includes(i)?'#112a32':'#fffce7';
  let svg='<svg role="img" viewBox="0 -7 '+width+' '+(h+8)+'" aria-label="Adjacent sides. Stations from the bottom: '+p.map(v=>isFinite(v)?v:'out').join(', ')+'.">';
  const rect=(x,y,w,d,c,r=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+d+'" fill="'+c+'" rx="'+r+'"/>';
  const dot=(x,y,r,c)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/>';
  for(let side=0;side<2;side++){
    const x=xaxis(side),z=side?14:6;
    svg+=rect(x-l,h-z,2*l,z,colors[0],.45)+rect(x-.8,h-z,1.6,z,'#fffce7');
    svg+='<path d="M'+(x-1.9)+' -5h3.8l-1.9 3z" fill="#142d34"/>';
  }
  for(let i=0;i<p.length;i++){
    const y=8*(p.length-1-i),ref=xaxis(i),index=i%2?width-4.6:4.6;
    const flip=i%4<2?1:-1,center=v=>ref+flip*(6*v-a);
    const on=i===decision.i,inkColor=ink(i);
    if(on)svg+=dot(index,y+7.8,4.35,'#0b5355');
    svg+='<text text-anchor="middle" font-size="5.1" font-weight="650" x="'+index+'" y="'+(y+9.6)+'" fill="'+(on?'#fff':'#344f52')+'">'+(i+1)+'</text>';
    const from=previous?.[i],q=p[i];
    if(!Number.isFinite(q)&&!Number.isFinite(from))continue;
    const toX=Number.isFinite(q)?center(q):ref+flip*(2*l+a+10);
    const oldX=from===undefined?toX:Number.isFinite(from)?center(from):ref+flip*(2*l+a+10);
    // Limit the exit to this column. Do not let a departing plate cross
    // over the alternate face in the second view.
    const clip=output.id+'-clip'+i;
    svg+='<clipPath id="'+clip+'">'+rect(ref-b,y,2*b,15.55,'white')+'</clipPath><g clip-path="url(#'+clip+')">';
    svg+='<g transform="translate('+toX+' '+y+')">';
    if(oldX!==toX&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
      svg+='<animateTransform attributeName="transform" type="translate" from="'+oldX+' '+y+'" to="'+toX+' '+y+'" dur=".32s" calcMode="spline" keySplines=".35 0 .25 1"/>';
    }
    svg+=rect(-l,0,2*l,15.55,colors[i+1],.55);
    const plus=flip*a;
    svg+=rect(plus-.8,0,1.6,15.55,inkColor)+rect(plus-2.7,3.5,5.4,1.6,inkColor);
    svg+=dot(-plus,4.3,2.5,inkColor);
    if(shortPlate)svg+='<path d="M-1.5 0H1.5L.25 2.9H-.25Z" transform="translate('+flip*(a-3)+' 0)" fill="'+inkColor+'"/>';
    for(let j=1;j<=m;j++){
      const x=flip*(a-j*6),mid=x+flip*3;
      svg+=rect(x-.55,0,1.1,3.5,inkColor)+rect(x-.55,12.35,1.1,3.2,inkColor);
      const ask=decision.trace.some(t=>t.i===i&&t.gap===j-1);
      if(ask)svg+='<circle cx="'+mid+'" cy="9.55" r="2.88" fill="#fff" stroke="#142d34" stroke-width=".38"/>';
      const c=ask?'#112a32':inkColor;
      if(j%2)svg+=dot(mid,9.55,1.8,c);
      else if(shortPlate)svg+='<path d="M-2 7.9H2L.25 11.3H-.25Z" transform="translate('+mid+' 0)" fill="'+c+'"/>';
      else svg+=rect(mid-1.95,8.95,3.9,1.2,c)+rect(mid-.6,7.6,1.2,3.9,c);
    }
    if(on){
      const d=flip*Math.sign(decision.to-q);
      svg+='<path d="M-2.5 0H2.5M.4-2.1 2.5 0 .4 2.1" transform="translate('+d*(a+4.7)+' 9.55) scale('+d+' 1)" stroke="'+inkColor+'" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.15" fill="none"/>';
    }
    svg+='</g></g>';
  }
  for(let side=0;side<2;side++){
    const x=xaxis(side);
    svg+='<path d="M'+x+' -1V'+(h-(side?14:6))+'" stroke="#172e32" stroke-width=".6" stroke-dasharray=".8 1.3" opacity=".65"/>';
  }
  output.innerHTML=svg+'</svg>';
}

let forkStops=[];
function movable(p,m){
  return [...new Set(availableSlides(p,m,true).map(move=>move.i))];
}
function findForks(){
  forkStops=[];
  for(let t=0;t<steps.length;t++){
    const p=state(t).p;
    if(!p.every(Number.isFinite))break;
    if(movable(p,m).length===3)forkStops.push(t);
  }
  if(!$('next-fork'))return;
  $('next-fork').hidden=!forkStops.length;
  $('next-fork').title='Jump between the '+forkStops.length.toLocaleString('en-US')+' stops with three movable plates';
}
function showEnds(enabled){
  $('end-live').hidden=!enabled;
  $('model').hidden=enabled;
  $('end-view').textContent=enabled?'3D view':'End views';
  $('end-view').setAttribute('aria-pressed',enabled);
  $('spread-tools').hidden=enabled;
  $('end-key').hidden=!enabled;
}
function markPlayback(p,index,backwards){
  const current=backwards?Math.ceil(at):index;
  const target=shortPlate?'./':'short.html';
  const mode=$('end-live').hidden?'':'&view=ends';
  $('compare-plate').href=target+'?n='+n+'&m='+m+'&step='+current+mode+(direction()<0?'&goal=close':'')+'#motion';
  const q=state(current).p;
  if(!$('end-live').hidden)
    endViews(p,m,readMarks(q,m,!backwards),null,$('end-live'));
  const alternate=$('other-slides');
  let msg='';
  if(at===index&&q.every(Number.isFinite)){
    if(!index)msg='Only plate 1 can start.';
    else{
      const undo=state(index+Number(backwards)).i;
      const extra=movable(q,m).find(i=>i!==state(index).i&&i!==state(index+1).i);
      msg='Plate '+(undo+1)+' goes back.'+(extra===undefined?'':' Plate '+(extra+1)+' is a detour.');
    }
  }
  alternate.textContent=msg;
}
function setupReader(){
  $('end-view').onclick=()=>{showEnds($('end-live').hidden);render();};
  if($('next-fork'))$('next-fork').onclick=()=>{
    const order=direction()>0?forkStops:forkStops.slice().reverse();
    go(order.find(t=>direction()*(t-at)>0)??order[0]);
  };
  let p,m,opening,history;
  const encode=()=>p.map(x=>x===.5?'T':isFinite(x)?x:'-').join('');
  const position=x=>x===.5?'the triangle':'tick '+x;
  const name=x=>x===0?'the tall plus':x===m?'the large dot':x===.5?'the triangle':'tick '+x;
  function draw(before){
    const hint=readMarks(p,m,opening),moves=availableSlides(p,m,opening);
    endViews(p,m,hint,before);
    $('read-open').setAttribute('aria-pressed',opening);
    $('read-close').setAttribute('aria-pressed',!opening);
    $('undo-slide').disabled=!history.length;
    $('input-error').textContent='';
    $('position').value=encode();
    $('reader-m').value=m;
    $('current-stops').textContent=encode();
    const {open,close}=remaining(p,m);
    $('open-left').textContent=open.toLocaleString('en-US');
    $('close-left').textContent=close.toLocaleString('en-US');
    const {i,to,trace}=hint;
    $('options-label').hidden=i===-1;
    let action;
    if(i===-1)action=opening?'All plates removed':'All pluses aligned';
    else if(to===Infinity)action='Remove plate '+(i+1);
    else action=(isFinite(p[i])?'Slide':'Insert')+' plate '+(i+1)+' to '+name(to);
    $('mark-action').textContent=action;
    const reason=$('why-slide');
    reason.replaceChildren();
    if(trace.length){
      const table=document.createElement('table');
      table.setAttribute('aria-label','Alignment checks for the selected move');
      const row=table.createTHead().insertRow();
      for(const title of ['To move','Required mark below','Aligned?']){
        const cell=document.createElement('th');
        cell.scope='col';
        cell.textContent=title;
        row.append(cell);
      }
      const body=table.createTBody();
      for(const t of trace){
        const check=body.insertRow();
        const symbol=t.need===0?'Tall plus':t.need===.5?'Triangle':'Large dot';
        check.insertCell().textContent='Plate '+(t.i+1);
        check.insertCell().textContent=symbol+' on plate '+t.i;
        check.insertCell().textContent=t.ok?'Yes':'No';
      }
      reason.append(table);
    }
    if(i===0&&isFinite(p[0])&&to!==Infinity){
      reason.append('Plate 1 has no plate below it. Slide it directly to the target mark.');
    }else if(to===Infinity){
      reason.append('Continue sliding the top plate off the stand as its large dot crosses the stripe.');
    }else if(i>=0&&!isFinite(p[i])){
      reason.append('Insert the plate with the pin facing up and the open end of the groove first.');
    }
    const buttons=$('slides');
    buttons.replaceChildren();
    if(i===-1)return;
    const correct=x=>x.i===i&&x.to===to;
    for(const move of moves.sort((a,b)=>Number(correct(b))-Number(correct(a)))){
      const button=document.createElement('button'),n=move.i+1;
      const insert=!isFinite(p[move.i]);
      button.textContent=move.to===Infinity?'Remove plate '+n:(insert?'Insert plate ':'Plate ')+n+' to '+position(move.to);
      if(correct(move))button.className='primary';
      button.setAttribute('aria-label',(correct(move)?'Recommended. ':'')+button.textContent);
      button.onclick=()=>{
        const focused=button===document.activeElement;
        history.push(p);
        const before=p;
        p=p.slice();p[move.i]=move.to;
        draw(before);
        if(focused)(buttons.firstElementChild||$('undo-slide')).focus({preventScroll:true});
      };
      buttons.append(button);
    }
  }
  function load(q,sections,goal){
    p=q.slice();m=sections;opening=goal;history=[];
    $('position-entry').open=false;
    draw();
  }
  function changeGoal(goal){opening=goal;draw();}
  $('read-open').onclick=()=>changeGoal(true);
  $('read-close').onclick=()=>changeGoal(false);
  $('undo-slide').onclick=()=>{
    if(history.length){const old=p;p=history.pop();draw(old);}
  };
  $('read-example').onclick=()=>{
    load([3,returnTick,1,0],3,true);
    $('reader').scrollIntoView({block:'center'});
  };
  $('read-current').onclick=()=>{
    // Read the last complete stop during playback, without changing goal.
    const j=direction()>0?Math.floor(at):Math.ceil(at);
    go(j);load(state(j).p,+$('m').value,direction()>0);
    $('reader').scrollIntoView({block:'center'});
  };
  $('reverse-here').onclick=()=>{
    $('direction').value=-direction();
    go(at);
  };
  $('read-position').onsubmit=e=>{
    e.preventDefault();
    const raw=$('position').value.toUpperCase().replace(/[\s,]/g,''),sections=+$('reader-m').value;
    const q=[...raw].map(c=>c==='-'?Infinity:c==='T' ? .5 : +c);
    const err=$('input-error');
    if(!(shortPlate?/^[0-9T]*-*$/:/^\d*-*$/).test(raw)||q.length<2||q.length>8||q.some(v=>v!==Infinity&&v>sections)){
      err.textContent='Use 2 to 8 ticks from 0 to '+sections+', with any dashes last.';return;
    }
    const invalid=q.findIndex((v,i)=>i&&(v===sections||v===.5)&&q[i-1]!==sections);
    if(invalid>=0){
      err.textContent=(q[invalid]===.5?'A triangle':'A dot')+' on plate '+(invalid+1)+' requires a dot on plate '+invalid+'. Check those ticks.';return;
    }
    if(shortPlate){
      const blocked=q.findIndex((v,i)=>i&&isFinite(v)&&v>0&&q[i-1]===0);
      if(blocked>=0){err.textContent='Plate '+blocked+' must stop at or beyond the triangle. Check that tick.';return;}
    }
    load(q,sections,opening);
  };
  load([3,returnTick,1,0],3,true);
}
