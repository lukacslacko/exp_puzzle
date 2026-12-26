'use strict';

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
  installJumps();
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
