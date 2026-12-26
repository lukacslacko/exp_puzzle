'use strict';
// Index a move in O(n) space and time, including the first removal.
// R(j) visits m short moves of the current plate with a repeat of
// the previous level between them. Only one subtrip contains the index.
function indexedSchedule(n,m) {
  const R=[0,1], F=[0,1];
  for(let i=2;i<=n;i++){
    R[i]=m+(m-1)*R[i-1];
    F[i]=F[i-1]+R[i];
  }
  if(!Number.isSafeInteger(F[n]+n))throw Error('Use BigInt for this size');
  function at(t){
    if(!Number.isInteger(t)||t<0||t>=F[n]+n)throw RangeError('Step');
    const p=Array(n).fill(0);
    if(!t)return {p};
    if(t>=F[n]){
      const i=n-1-(t-F[n]);
      p.fill(m,0,i);p.fill(Infinity,i);
      return {p,i,t:Infinity};
    }
    let j=1,forward=true;
    while(F[j]<t)j++;
    p.fill(m,0,j-1);
    t-=F[j-1];
    while(j>1){
      const size=1+R[j-1],q=1+Math.floor((t-1)/size);
      p[j-1]=forward?q:m-q;
      t=(t-1)%size;
      // The lower trip always starts by returning from the far end.
      forward=q%2===0;
      if(t===0){
        p[j-2]=forward?0:m;
        break;
      }
      j--;
    }
    if(j===1)p[0]=forward?m:0;
    return {p,i:j-1,t:p[j-1]};
  }
  const top=Array.from({length:m},(_,j)=>F[n-1]+1+j*(1+R[n-1]));
  return {length:F[n]+n,at,top};
}
{
  const k=Number(new URLSearchParams(location.search).get('k'));
  if(Number.isInteger(k)&&k>=1&&k<=4)document.getElementById('n').value=k+1;
}
function showSize(k,steps){
  const b=2**k;
  $('m').value=b+1;
  $('levels').value=k;growth();
  $('spec').textContent=(b+1)+' sections · '+6*(b+1)+' mm travel';
  $('mult').textContent=Array(k).fill(b).join(' × ')+' = '+(b**k).toLocaleString('en-US');
  $('pack').href='files/scale-'+k+'.zip';
  $('pack').textContent='Size '+k+' ZIP ↓';
  $('jump').max=steps.length-1;
  $('jump').onchange=()=>{
    if($('jump').value!=='')go(pointOnPath(Math.max(0,Math.min(steps.length-1,Math.round(+$('jump').value)))));
  };
  $('jump').onkeydown=e=>{if(e.key==='Enter')$('jump').blur();};
  $('top').onclick=()=>{
    const k=nextTop();
    if(k!==undefined)go(k);
  };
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
// Beyond the four STL sizes we only need exact integer arithmetic.
function growth(){
  const k=+$('levels').value,b=1n<<BigInt(k),m=b+1n;
  let r=1n,total=1n+BigInt(k);
  for(let i=0;i<k;i++){r=m+b*r;total+=r;}
  const format=x=>x.toLocaleString('en-US');
  $('level').textContent=k;
  $('required').textContent=format(total);
  $('bits').textContent=k+' interfaces · '+(k+2)+' pieces · '+format(m)+' sections';
  $('span').textContent=format(12n*m+39n)+' mm';
  $('pitch').textContent=(54/Number(m)).toLocaleString('en-US',{maximumSignificantDigits:4})+' mm';
  $('exponent').textContent=k*k;

}
document.getElementById('levels').oninput=growth;
