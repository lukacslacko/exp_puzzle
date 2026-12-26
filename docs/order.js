'use strict';
// This page shares the two-shuttle mechanics with stride.html.
let order='PL';
function squareOrder(k,offset=0){
  for(let s=0;s<=k;s++){
    const p=2**s,A=((k+offset)**2+1-p)/3;
    if(!Number.isInteger(A)||A<k-s)continue;
    const counts=Array.from({length:s},(_,j)=>Math.floor(A/(2**j))%2);
    counts.push(Math.floor(A/p));
    let extra=k-s-counts.reduce((x,y)=>x+y,0);
    if(extra<0)continue;
    for(let j=s;j>0;j--){
      const cut=Math.min(extra,counts[j]);
      counts[j]-=cut;counts[j-1]+=2*cut;extra-=cut;
    }
    return counts.reverse().map(c=>'L'.repeat(c)).join('P');
  }
  throw Error('Missing order');
}
function exponents(word){
  const list=[0];
  for(const cam of word)list.push(cam==='P'?list.at(-1)*2+1:list.at(-1)+3);
  return list;
}
function configureOrder(args){
  if(/^[LP]{1,4}$/.test(args.get('order')||''))order=args.get('order');
  else if(+args.get('k')>=1&&+args.get('k')<=4&&Number.isInteger(+args.get('k')))order=squareOrder(+args.get('k'));
  $('k').value=order.length;
  $('k').onchange=$('preset').onclick=()=>{order=squareOrder(+$('k').value);select();};
  $('swap').onclick=()=>{order=Array.from(order).reverse().join('');select();};
  $('power-count').oninput=powerComparison;
  $('basis').onchange=powerComparison;
  if(args.get('count')==='all')$('basis').value=4;
  if(args.get('count')==='moving')$('basis').value=3;
  powerComparison();
}
function updateOrder(P){
  const word=P.word;
  const ideal=plan(word.length,false,word),printed=plan(word.length,true,word);
  const trail=exponents(word);
  $('letters').innerHTML=Array.from(word,(ch,i)=>{
    const line=ch==='P'?'M6 38 Q34 38 62 10':'M6 38 L62 31';
    return '<button class="cam '+ch+'" aria-label="Cam '+(i+1)+' is '+(ch==='L'?'straight':'parabolic')+'. Change wall.">'+
      '<svg aria-hidden="true" viewBox="0 0 68 45"><path d="'+line+'V5H6Z" fill="currentColor" opacity=".14"/><path d="'+line+'" fill="none" stroke="currentColor" stroke-width="3"/></svg>'+
      '<span>Q'+(i+1)+' · '+ch+'</span></button>';
  }).join('');
  Array.from($('letters').children).forEach((el,i)=>el.onclick=()=>{
    order=order.slice(0,i)+(order[i]==='P'?'L':'P')+order.slice(i+1);select();
    $('letters').children[i].focus({preventScroll:true});
  });
  $('swap').disabled=word===Array.from(word).reverse().join('');
  $('preset').disabled=word===squareOrder(word.length);
  $('wall-order').textContent=word;
  $('trail').textContent=trail.join(' → ');
  $('ideal-gap').textContent=mm(ideal.d);
  $('print-gap').textContent=mm(printed.d);
  $('i-steps').textContent=fmt(ideal.end);
  $('p-steps').textContent=fmt(printed.end);
  $('rowfiles').textContent=Array.from('L'+word,(ch,i)=>
    (i===P.k?'head':(P.k-i)%2?'X':'Y')+'-'+ch).join(' → ');
  $('xdesc').textContent=P.slack?'The measured distances here use the STL geometry, including the 0.30 mm allowance on both sides of the tooth.':'The distance calculation uses the exact wall. The displayed parabolas are drawn with short chords.';
  $('point-order').href='?order='+word+'&fit='+(P.slack?'stl':'ideal')+'#motion';
}
function powerComparison(){
  const offset=+$('basis').value;
  $('power-count').min=offset?9:1;
  if(offset&&+$('power-count').value<9)$('power-count').value=9;
  const k=+$('power-count').value,word=squareOrder(k,offset),target=(k+offset)**2;
  $('square-symbol').textContent=offset===4?'N²':offset===3?'n²':'k²';
  $('basis-hint').textContent=offset?'Squaring '+(k+offset)+(offset===4?' total pieces.':' moving pieces.')+' These orders start at nine cams.':'Squaring the number of active cams.';
  const code=exponents(word);
  $('how-many').textContent=k;
  $('word').textContent=word;
  $('prog-power').textContent=code.join(' → ');
  $('linear-e').textContent=fmt(3*k);
  $('square-e').textContent=fmt(target);
  $('double-e').textContent=fmt(2**k-1);
  $('demonstrate').hidden=k>4;
  $('demonstrate').href='?order='+word+'#motion';
  const values=[3*k,target,2**k-1];
  for(const [i,id] of ['linear','middle','double'].entries()){
    const bar=$(id+'-fill');
    bar.style.width=100*values[i]/Math.max(...values)+'%';
    $(id+'-amount').textContent=values[i]<34?'12 / '+fmt(2**values[i])+' mm':'about '+fmt(1+Math.floor(values[i]*Math.log10(2)))+' digits in the divisor';
  }
  $('power-pieces').textContent=(k+4)+' pieces';
}
