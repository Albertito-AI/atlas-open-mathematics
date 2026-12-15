(()=>{
'use strict';
const $=s=>document.getElementById(s), a=Math.sqrt(242/544);
const draw=()=>{
 const phase=+$('turn').value/100,loss=+$('loss').value/100;
 const point=p=>[Math.cos(2*Math.PI*p),-Math.sin(2*Math.PI*p)].map(v=>v*Math.exp(-loss*2*Math.PI*p/a));
 const series=Array.from({length:361},(_,i)=>point(i/180));
 const fmt=n=>Math.abs(n)<0.0005?'0.000':n.toFixed(3);
 const [x,y]=point(phase);
 $('time').textContent=phase.toFixed(2)+' turns';
 $('damping').textContent=loss.toFixed(2);
 $('cycle').textContent='36   '+fmt(x)+'     /     85   '+fmt(y);
 $('energy').textContent='Model time '+(2*Math.PI*phase/a).toFixed(2)+'  ·  '+(100*(x*x+y*y)).toFixed(1)+'% of initial energy';
 const path=f=>'M'+series.map((pt,i)=>f(pt,i).map(v=>v.toFixed(2)).join(' ')).join('L');
 for(const j of [0,1]){
  $('trace'+j).setAttribute('d',path((v,i)=>[230+1.08*i,121-79*v[j]]));
  $('marker'+j).setAttribute('cx',230+194.4*phase);
  $('marker'+j).setAttribute('cy',121-79*[x,y][j]);
 }
 $('orbit').setAttribute('d',path(([u,v])=>[107+79*u,121-79*v]));
 $('hand').setAttribute('d','M107 121L'+(107+79*x)+' '+(121-79*y));
 $('ball').setAttribute('cx',107+79*x);$('ball').setAttribute('cy',121-79*y);
 $('bar').setAttribute('x1',230+194.4*phase);$('bar').setAttribute('x2',230+194.4*phase);
};
$('turn').oninput=$('loss').oninput=draw;draw();
$('reset').onclick=()=>{$('turn').value=0;$('loss').value=0;draw()};
const tiles=window.rankInputs.support, ids=Array.from({length:243},(_,i)=>i);
const word=i=>i.toString(3).padStart(5,'0');
const v=ids.map(i=>tiles.includes(242-i)?(-1)**[...word(i)].reduce((s,d)=>s+Number(d),0):0);
const slots=ids.filter(i=>v[i]);
let y;
function erase(){
 $('sum').textContent='One output is hidden. Try reconstructing it from the other 242.';
 const at=+$('erase').value;
 $('dots').innerHTML=ids.map(i=>'<i class="'+(i===at?'lost':v[i]?'in':'')+'"></i>').join('');
 $('known').textContent=(v[at]?'16 of 17':'All 17')+' checked positions are visible.';
}
function generate(){
 // A synthetic log of 242 session counts. Reserve unused input 242.
 const raw=ids.map(i=>i===242?0:(i*7+Math.floor(i/4)*5+Number($('count').value))%31);
 y=ids.map(i=>ids.reduce((s,j)=>{
  let t=0,sign=1;const b=word(j),a=word(i);
  for(let k=0;k<5;k++){
   if(a[k]===b[k])return s;
   t=3*t+Number(a[k])+Number(b[k])-1;
   if(a[k]>b[k])sign=-sign;
  }
  return s+(tiles.includes(t)?sign*raw[j]:0);
 },0));
 if(v.reduce((s,p,i)=>s+p*y[i],0)!==0)throw Error('Input check failed');
 $('sample').textContent='First six sample counts  ·  '+raw.slice(0,6).join(', ');
 erase();
}
$('recover').onclick=()=>{
 const at=+$('erase').value;
 const total=v.reduce((s,w,i)=>i===at?s:s+w*y[i],0);
 if(!v[at]){
  $('sum').textContent='No unique answer. The coefficient of output '+at+' is zero. Both '+y[at]+' and '+(y[at]+1)+' satisfy the check. The original was '+y[at]+'.';return;
 }
 const answer=-total/v[at];
 $('sum').textContent='Remaining signed sum '+total+'. Missing coefficient '+(v[at]>0?'+1':'−1')+'. Recovered output '+answer+'. '+(answer===y[at]?'Matches the hidden value.':'Check failed.');
 $('dots').children[at].className='in found';
};
$('erase').onchange=erase;$('count').onchange=generate;generate();
})();
