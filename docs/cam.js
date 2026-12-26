'use strict';
// In the upper slide coordinates the lower pin spans [u,u+4] × [v-4,v].
// Its top-left corner meets the monotone face first.
{
  const face=(v,mode)=>{
    if(mode==='square')return Math.min(v,12)**2/24;
    if(v<=1){
      if(v===0||mode==='print')return 0;
      return v*2**(-1-2*Math.sqrt(9+Math.log2(1/v)));
    }
    const a=mode==='print'?0:1/128;
    if(v<4)return a+(v-1)*(1-a)/3;
    if(v<8)return 1+.75*(v-4);
    return Math.min(8,v-4);
  };
  const display=x=>x>0&&x<.0001?x.toExponential(3).replace('e-',' × 10<sup>−')+'</sup> mm':mm(x);
  let u=12,index=1,lastOutput=0;
  function show(){
    const mode=$('profile').value;
    const gain=mode==='print'?.30:0;
    const curve=x=>face(x,mode)+gain;
    const v=lastOutput=curve(u);
    const s=17,left=55,base=193;
    let path='M'+left+' '+(base-s*curve(0));
    for(let i=1;i<=320;i++)path+='L'+(left+s*i/20)+' '+(base-s*curve(i/20));
    const x=left+s*u,y=base-s*v;
    $('cam-outline').setAttribute('d',path);
    $('cam-fill').setAttribute('d',path+'V15H'+left+'Z');
    $('cam-pin').setAttribute('transform','translate('+x+' '+y+')');
    $('cam-guides').setAttribute('d','M'+left+' '+y+'H'+x+'V'+base);
    $('input-mm').innerHTML=display(u);$('output-mm').innerHTML=display(v);
    $('pin-x').value=u;
    $('iteration').textContent=index+' / 6';
    $('feed').disabled=index>=6;
    $('profile-desc').textContent=mode==='print'?'This wall includes the 0.30 mm allowance in the cam. The tooth adds another 0.60 mm to the stride.':
      mode==='square'?'In units of 24 mm the wall squares the input. The drawing uses the same 4 mm test pin for comparison.':
      'This face is repeated at every level. Below 1 mm it changes to a shallow curved tip.';
  }
  $('pin-x').oninput=e=>{u=+e.target.value;index=1;show();};
  $('restart-cam').onclick=$('profile').onchange=()=>{u=12;index=1;show();};
  $('feed').onclick=()=>{if(index<6){u=lastOutput;index++;show();}};
  show();
}
