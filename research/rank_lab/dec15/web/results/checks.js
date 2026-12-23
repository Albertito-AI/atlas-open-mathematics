(()=>{
'use strict';
const $=id=>document.getElementById(id),{support,cases}=window.rankInputs;
const word=n=>n.toString(3).padStart(5,'0');
const valid=(a,n)=>a.length===n&&new Set(a).size===n&&a.every(v=>Number.isInteger(v)&&v>=0&&v<243);
function requireCheck(ok){if(!ok)throw Error('Check failed. Examine the input and source.')}
function neighbour(r,t){
  const digits=word(t);
  return [...word(r)].some((v,k)=>v===digits[k])?-1:363-r-t;
}
function run(){
 requireCheck(valid(support,17));
 const live=new Set(Array.from({length:242},(_,k)=>k)),steps=[];
 const row=Array.from(live,r=>support.map(t=>[neighbour(r,242-t),t]).filter(([c])=>c>=0&&c<242));
 while(live.size){
  const i=[...live].find(k=>row[k].filter(([c])=>live.has(c)).length===1);
  requireCheck(i!==undefined);
  const [j,t]=row[i].find(([c])=>live.has(c));
  requireCheck(i!==j&&row[j].some(([c,b])=>c===i&&b===t));
  live.delete(i);live.delete(j);steps.push([i,j,t]);
 }
 requireCheck(steps.length===121);
 function show(){
  const k=Number($('step').value),[i,j,t]=steps[k-1];
  $('stage').textContent='Step '+k+' of 121';
  $('leaf').textContent='Row '+i+' has just one neighbour left, column '+j+' in tile '+t+'. Remove both indices. '+(242-2*k)+' remain.';
 }
 $('step').oninput=show;show();
 $('pairResult').textContent='All '+steps.length+' pairs removed. With unit weights the determinant is 1.';
}
try{run()}catch(e){$('pairResult').textContent=e.message}
$('check15').onclick=()=>{
 try{
  requireCheck(cases.length===23);
  const seen=new Set();
  cases.forEach(([terms,rows,cols],i)=>{
   requireCheck(valid(terms,15)&&valid(rows,i<11?6:104)&&valid(cols,i<11?4:75));
   seen.add(terms.slice().sort((a,b)=>a-b).join(','));
   const linked=new Set(rows.flatMap(r=>terms.map(t=>neighbour(r,t))).filter(x=>x>=0));
   requireCheck(linked.size===cols.length&&cols.every(c=>linked.has(c))&&rows.length-linked.size>=2);
  });
  requireCheck(seen.size===23);
  $('out15').textContent='23 certificates checked. Eleven confine 6 rows to 4 columns. Twelve confine 104 rows to 75 columns.';
 }catch(e){$('out15').textContent=e.message}
};
let worker;
const output=$('out14'),button=$('check14');
function stop(message){if(worker)worker.terminate();worker=null;output.textContent=message;button.textContent='Replay up to 14 terms'}
button.onclick=()=>{
 if(worker){stop('Stopped. No result recorded.');return}
 try{
  worker=new Worker('replay.js');
  worker.onmessage=({data:d})=>{
   if(d.type==='progress'){output.textContent=d.phase+' · '+d.done+' / '+d.total;return}
   if(d.type==='result'&&d.fourSets===1663740&&d.representatives===144&&d.sliceFull===162&&d.sliceCases===162&&d.minForced===4&&d.cases.join() ==='9668,9824'&&d.minLoss.join()==='13,12'&&d.options.join()==='3189,25001'&&d.fiveSets.join()==='54,648'){
    stop('Reproduced 162 slice cases, 144 symmetry classes and 19,492 final checks. Every case excludes rank 242.');
   }else stop(d.message||'Counts differ from the record. Inspect the source.');
  };
  worker.onerror=()=>stop('Worker unavailable. Use node replay.js from the download.');
  button.textContent='Stop replay';worker.postMessage('start');
 }catch(e){stop('Worker unavailable. Run node replay.js from the download.')}
};
})();
