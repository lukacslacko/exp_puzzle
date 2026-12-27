'use strict';
const $=id=>document.getElementById(id);
const marked=!!$('marks');
const shortened=marked&&shortPlate;
const fan=document.body.dataset.puzzle==='fan';
const mono=document.body.dataset.puzzle==='mono';
const scaled=document.body.dataset.puzzle==='scale';
const graded=document.body.dataset.puzzle==='bands';
const selectable=document.body.dataset.puzzle==='selector';
const multi=graded||selectable;
const stair=document.body.dataset.puzzle==='stair';
const noun=fan?'blade':'plate';
const colors=['#23434a','#107886','#1bb197','#f3b641','#ee6e3e','#d33e42','#8a568a','#5567af','#007c8a'];
let n,m,steps,models,at=0,sign=0,prevTime,stopAt,version=0;
const direction=()=>Number($('direction').value);
const pointOnPath=t=>direction()===1?t:steps.length-1-t;
const state=i=>steps.at(i);
const view=new View($('model'),render);
function schedule(n,m){
  const p=Array(n).fill(0),out=[{p:[...p]}];
  function move(i,t){
    if(i===0&&p[0]!==t){p[0]=t;out.push({i,t,p:[...p]});return;}
    while(p[i]!==t){
      const d=Math.sign(t-p[i]);
      const j=Math.min(p[i],p[i]+d);
      move(i-1,mono?[3,0,2][j]:j%2?0:m);
      p[i]+=d;out.push({i,t:p[i],p:[...p]});
    }
  }
  for(let i=n-1;i>=0;i--){
    if(p[i]!==m){move(i,m);out.pop();}
    p[i]=Infinity;out.push({i,t:Infinity,p:[...p]});
  }
  if(shortened){
    // On the opening path every slide back ends at the triangle.
    // The untouched bottom-up prefix at home still starts on pluses.
    for(const row of out){
      if(row.t===0)row.t=.5;
      row.p=row.p.map((v,i)=>v===0&&row.p[i+1]>0 ? .5 : v);
    }
  }
  return out;
}
function count(n,m){
  if(mono){
    let a=1,b=0,c=0,total=0;
    for(let i=1;i<n;i++){
      total+=3*a+2*b+c;
      [a,b,c]=[1+a+b,a+c,1];
    }
    return total+a+b+c;
  }
  let r=1,f=1;
  for(let i=1;i<n;i++){r=m+(m-1)*r;f+=r;}
  return f+n-1;
}
function drawTracks(p){
  if(graded)return diagram(p);
  const s=80/m;
  function location(u,v){
    if(!fan)return [10+s*u,90-s*v];
    const a=(u*8-12)*Math.PI/180,b=(v*8-12)*Math.PI/180;
    const x=96-48*Math.cos(b)+35*Math.sin(b),y=-48*Math.sin(b)-35*Math.cos(b);
    return [2.05*(x*Math.cos(a)+y*Math.sin(a)-32),2.05*(-y*Math.cos(a)+x*Math.sin(a)-12)];
  }
  let path='M10 90';
  for(let i=0;i<m;i++)path+=' H'+(i%2?10+(shortened?s/2:0):90)+' v-'+s;
  if(mono)path='M10 90 H90 V63.333 H10 V36.667 H63.333 V10';
  if(fan){
    path='M';
    let prev=[0,0];
    for(const to of [[3,0],[3,1],[0,1],[0,2],[3,2],[3,3.55]]){
      for(let j=0;j<=16;j++){
        path+=location(...to.map((v,k)=>prev[k]+j/16*(v-prev[k]))).join(',')+' ';
      }
      prev=to;
    }
  }
  $('tracks').innerHTML=Array.from({length:n-1},(_,i)=>{
    const pin=i+(fan?2:1),slot=i+(fan?1:2);
    const [x,y]=p[i+1]>3.55&&fan?[0,-1]:location(p[i],p[i+1]);
    return '<svg viewBox="-3 -3 106 133" role="img" aria-label="Pin '+pin+' in '+noun+' '+slot+'"><path d="'+path+'" stroke="'+colors[slot]+'" stroke-linejoin="round" stroke-width="'+(fan?9:m===3?14:Math.min(10,48/m))+'" opacity="'+(y<0?.12:.7)+'" fill="none"/>'+
    (y>=0?'<circle cx="'+x+'" cy="'+y+'" r="'+Math.min(7,28/m+1)+'" stroke="white" stroke-width="1.5" fill="'+colors[pin]+'"/>':'')+
    '<text text-anchor="middle" x="50" y="122" font-size="16" fill="#435e60">'+(i+1)+' / '+(i+2)+'</text></svg>';
  }).join('');
}
function render(){
  if(!steps)return;
  const end=steps.length-1, index=Math.floor(at), next=Math.min(end,index+1);
  const f=at-index, mix=f*f*(3-2*f), p=state(index).p.slice(), a=m*3,w=multi?band.span/2:6*m+(scaled?19.5:22.5);
  const backwards=(sign||direction())<0;
  const move=state(next), current=backwards?state(Math.ceil(at)):move;
  let lift=0;
  if(f>0){
    const i=move.i;
    if(move.t!==Infinity)p[i]+=(move.t-p[i])*mix;
    else if(multi){
      const far=lastStation(i);
      p[i]=mix<.28?p[i]+(far-p[i])*mix/.28:far+(mix-.28)/.72*3*w/spacing(i);
    }else if(mix<.28)p[i]+=(m-p[i])*mix/.28;
    else if(fan){
      p[i]=m+(130-12)/8*Math.min(1,(mix-.28)/.48);
      lift=170*Math.max(0,(mix-.76)/.24);
    }else p[i]=m+(scaled?3*m+12:40-m)*(mix-.28)/.72;
  }
  const same=selectable&&band.span===195;
  const expanded=$('explode').checked, pitch=expanded?30:fan?8.4:same?9:8;
  const height=n*pitch;
  if(marked)markPlayback(p,index,backwards);
  if(models&&(!marked||$('end-live').hidden)){
    const width=stair?161+4*n:fan?178:mono?155:2.98*w;
    const focus=stair?[25+2*n,25+2*n,height*.5-4]:[same?6:0,0,height*.5-5];
    view.begin([width,Math.max(width*.85,height+(fan?115:mono||stair?106:2.05*w))],focus);
    if(marked)markedDraw(models[0],v=>v,0);
    else view.draw(models[0],v=>v,colors[0]);
    p.forEach((v,i)=>{
      if(!Number.isFinite(v))return;
      if(stair){
        const off=(i+1)*6, d=9-6*v;
        view.draw(models[1+i%2],([x,y,z])=>[x+off+(i%2?0:d),y+off+(i%2?d:0),z+pitch*(i+1)],colors[i+1]);
        return;
      }
      if(fan){
        const angle=(180*(i%2)+8*v-12)*Math.PI/180;
        const c=Math.cos(angle),s=Math.sin(angle);
        view.draw(models[1],([x,y,z])=>[x*c-y*s+(i%2?48:-48),x*s+y*c,z+pitch*(i+1)+(move.i===i?lift:0)],colors[i+1]);
        return;
      }
      const axis=(i+Number(mono||same))%4,cos=[1,0,-1,0][axis],sin=[0,1,0,-1][axis];
      const offset=multi?bandOffset(i,v):6*v-a;
      const world=([x,y,z])=>[(x+offset)*cos-y*sin,(x+offset)*sin+y*cos,z+pitch*(i+1)];
      if(marked)markedDraw(models[1],world,i+1);
      else view.draw(models[1],world,colors[i+1]);
    });
    view.end();
  }
  drawTracks(p);
  const progress=pointOnPath(at);
  $('now').textContent=(sign*direction()<0?Math.ceil(progress):Math.floor(progress)).toLocaleString('en-US');
  $('total').textContent='of '+end.toLocaleString('en-US')+' steps';
  if(scaled||multi)updateSize(progress);
  if(selectable)mapMarker(index);
  $('time').value=Math.round(progress);
  $('prev').disabled=$('first').disabled=progress===0;
  $('next').disabled=$('last').disabled=progress===end;
  $('play').textContent=sign?'Pause':progress===end?'Replay':'Play';
  $('dot').style.background=colors[(current?.i??-1)+1];
  if(backwards && at===0)$('action').textContent='Assembled';
  else if(!backwards && at===end)$('action').textContent='All moving pieces removed';
  else {
    const i=current.i;
    const target=backwards?state(Math.ceil(at)-1).p[i]:current.t;
    const what=noun+' '+(i+1);
    const insert=backwards&&current.t===Infinity;
    const text=target===Infinity?'remove '+what:(insert?'insert ':'')+what+' to station '+target+(multi?' ('+bandOffset(i,target)+' mm)':'');
    const tick=marked&&Number.isFinite(target)?(target===0?' (+)':target===m?' (●)':target===.5?' (▼)':''):'';
    $('action').textContent=(f?'In motion · ':'Next · ')+text+tick;
  }
}
function go(value){sign=0;at=value;render();}
function animate(t){
  if(!sign)return;
  const dt=Math.max(0,Math.min(.09,(t-prevTime)/1000));
  prevTime=t;
  at+=dt*sign*Number($('speed').value)/.8;
  if((at-stopAt)*sign>=0){go(stopAt);return;}
  render();requestAnimationFrame(animate);
}
function run(target){
  if(target===at)return;
  const on=!!sign;
  sign=Math.sign(target-at);stopAt=target;prevTime=performance.now();
  if(!on)requestAnimationFrame(animate);
}
async function init(){
  const rev=++version;
  n=+$('n').value;m=+$('m').value;
  if(scaled)m=2**(n-1)+1;
  if(multi){band=selectBand();n=+$('n').value;m=+$('m').value;}
  const name=multi?band.name:scaled?'scale-'+(n-1):m===3?'cross':'five',w=multi?band.span/2:6*m+(scaled?19.5:22.5),l=multi?band.length:3*m+(scaled?6:9);
  steps=graded?bandSchedule(n):(scaled||selectable)?indexedSchedule(n,m):schedule(n,m);
  if(marked)findForks();
  if(scaled)showSize(n-1,steps);
  if(multi)showBand();
  if(steps.length!==(graded?Number(bandCount(n-1).total):count(n,m))+1)throw Error('schedule mismatch');
  $('time').max=steps.length-1;
  models=null;go(pointOnPath(0));
  try{
    if(stair){
      const files=await Promise.all([
        stl('files/stair-stand.stl',([x,y,z])=>[x-16,y-12,z-12]),
        stl('files/stair-x.stl',([x,y,z])=>[z-21,y-14,6-x]),
        stl('files/stair-y.stl',([x,y,z])=>[x-14,z-21,6-y])]);
      if(rev===version){models=files;render();}
      return;
    }
    if(selectable&&band.span===195){
      const blade=await stl('files/identical.stl',([x,y,z])=>[42-z,y-97.5,x-21]);
      const base={pts:blade.pts.map(([x,y,z])=>[x+42,y,z]),triangles:blade.triangles};
      if(rev===version){models=[base,blade];render();}
      return;
    }
    if(mono){
      const blade=await stl('files/mono.stl',([x,y,z])=>[22-z,y-54.5,x-19]);
      const base={pts:blade.pts.map(([x,y,z])=>[x+19,y,z]),triangles:blade.triangles};
      if(rev===version){models=[base,blade];render();}
      return;
    }
    const files=fan?await Promise.all([
      stl('files/fan-stand.stl',([x,y,z])=>[x-66,y-18,z-19]),
      stl('files/fan-blade.stl',([x,y,z])=>[x+3.09022845,54.44722215-y,-z])]):await Promise.all([
      stl('files/'+name+'-stand.stl',([x,y,z])=>[x-w,y-w,z-14]),
      stl('files/'+(shortened?'short-'+m:name)+'-plate.stl',([x,y,z])=>[l-z,y-w,x-19])]);
    if(rev===version){
      models=marked?files.map((mesh,i)=>inkEnds(mesh,w,i===0)):files;
      render();
    }
  }catch(e){$('action').textContent='Unable to load STL files. Open via HTTP to view the 3D model.';console.error(e);}
}
$('direction').onchange=$('first').onclick=()=>go(pointOnPath(0));
$('prev').onclick=()=>run(pointOnPath(Math.max(0,Math.ceil(pointOnPath(at))-1)));
$('last').onclick=()=>go(pointOnPath(steps.length-1));
$('next').onclick=()=>run(pointOnPath(Math.min(steps.length-1,Math.floor(pointOnPath(at))+1)));
$('play').onclick=()=>{
  if(sign){go(at);return;}
  if(pointOnPath(at)===steps.length-1)go(pointOnPath(0));
  run(pointOnPath(steps.length-1));
};
$('time').oninput=e=>go(pointOnPath(+e.target.value));
$('export').onclick=()=>{
  const textStation=t=>Number.isFinite(t)?t:'out';
  const unit=fan?'degrees':'mm';
  const coordinate=(t,i)=>Number.isFinite(t)?multi?bandOffset(i,t):(fan?8:6)*(t-m/2):'out';
  const lines=['step,'+noun+',action,from_station,to_station,from_'+unit+',to_'+unit];
  for(let j=1;j<steps.length;j++){
    const from=pointOnPath(j-1),to=pointOnPath(j);
    const i=state(Math.max(from,to)).i,a=state(from).p[i],b=state(to).p[i];
    const action=a===Infinity?'insert':b===Infinity?'remove':fan?'rotate':'slide';
    lines.push([j,i+1,action,textStation(a),textStation(b),coordinate(a,i),coordinate(b,i)].join(','));
  }
  const link=document.createElement('a');
  link.href=URL.createObjectURL(new Blob([lines.join('\r\n')+'\r\n'],{type:'text/csv'}));
  link.download=[multi?band.name:document.body.dataset.puzzle||'cross',n,m,direction()===1?'out':'in'].join('-')+'.csv';
  link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000);
};
$('reset').onclick=()=>{if(marked)showEnds(false);view.reset();$('explode').checked=false;render();};
$('explode').onchange=render;
$('n').onchange=$('m').onchange=init;
if(selectable)$('span').onchange=init;
if(scaled||multi)growth();
else $('counts').innerHTML=Array.from({length:7},(_,i)=>'<tr><td>'+(i+2)+'</td>'+(fan||mono||stair?[3]:[3,5]).map(a=>'<td>'+count(i+2,a).toLocaleString('en-US')+'</td>').join('')+'</tr>').join('');
if(marked){
  const url=new URLSearchParams(location.search);
  if([3,5].includes(+url.get('m')))$('m').value=+url.get('m');
  if(/^[2-8]$/.test(url.get('n')))$('n').value=url.get('n');
  setupReader();
  if(url.get('view')==='ends')showEnds(true);
  if(url.get('goal')==='close')$('direction').value=-1;
  $('example').onclick=example;
  init();
  if(/^\d+$/.test(url.get('step')))go(Math.min(steps.length-1,+url.get('step')));
}else init();
if($('five-link')){
  $('five-link').onclick=()=>{$('m').value=5;$('n').value=5;init();};
  document.querySelector('#designs tbody a').onclick=()=>{$('m').value=3;$('n').value=5;init();};
}
