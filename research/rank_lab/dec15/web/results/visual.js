// Tan Rank Lab. The support is "Positive seventeen A" from examples.json.
// Each digit of a tile ordinal indexes a pair. Matrix indices start at zero.
(() => {
  'use strict';
  const root = document.getElementById('atlas5');
  if (!root || root.querySelector('.a5body')) return;
  const support = [0,16,39,47,52,64,90,109,113,150,158,160,166,182,186,211,224];
  const pairs = ['01','02','12'];
  const word = n => n.toString(3).padStart(5,'0');
  const seq = (n, f) => Array.from({length:n}, (_,i) => f(i));
  const sign = n => n > 0 ? '+1' : '−1';
  // Fix the first row bit to zero to enumerate only the upper triangle.
  function edges(tile) {
    const p = [...word(tile)].map(d => pairs[d]);
    return seq(16, mask => {
      let a = 0, b = 0, s = 1;
      p.forEach((pair,i) => {
        const k = (mask >> (4-i)) & 1;
        a = 3*a + Number(pair[k]);
        b = 3*b + Number(pair[1-k]);
        if (k) s = -s;
      });
      return {a,b,s};
    });
  }
  const sets = support.map(edges);
  const degree = new Uint8Array(243);
  for (const {a,b} of sets.flat()) { degree[a]++; degree[b]++; }
  root.innerHTML = `<style>
#atlas5{color:#102e31;background:#faf8f1;font:1rem/1.5 system-ui,sans-serif;container-type:inline-size;font-variant-numeric:tabular-nums;min-width:0}
#atlas5 .a5body{display:grid;gap:1rem;align-items:center;border-block:1px solid #afc3bb;padding:1.1rem 0}
#atlas5 .a5plot{min-width:0;max-width:43rem;width:100%;margin:auto}
#atlas5 svg{display:block;width:100%;height:auto;max-width:100%;overflow:visible}
#atlas5 .a5eyebrow{color:#00665f;text-transform:uppercase;font:.8rem/1.45 system-ui,sans-serif;font-weight:750;letter-spacing:.1em;margin:0 0 .35rem}
#atlas5 .a5title{font:normal 1.85rem/1.17 Georgia,serif;letter-spacing:-.03em;margin:.3rem 0 .75rem}
#atlas5 .a5tools{min-width:0}
#atlas5 .a5tools p{font-size:.94rem;margin:.65rem 0 0;max-width:46ch;color:#294b49}
#atlas5 .a5tools label{display:block;color:#102e31;font-weight:650;font-size:.94rem;margin:0}
#atlas5 .a5control{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.12fr);gap:.65rem;margin:.8rem 0}
#atlas5 select,#atlas5 button{width:100%;appearance:auto;min-height:44px;border:1px solid #738e88;border-radius:4px;color:#102e31;background:#fffdf6;padding:.45rem .5rem;font:600 1rem/1.3 system-ui,sans-serif;cursor:pointer;margin:.25rem 0 0}
#atlas5 button{font-size:.91rem;font-weight:580;padding:.48rem .65rem;margin:0}
#atlas5 select:hover,#atlas5 button:hover{border-color:#00665f;background:#edf4eb}
#atlas5 :focus-visible{outline:3px solid #bc4624;outline-offset:3px}
#atlas5 .a5stat{padding:.85rem 0;border-block:1px solid #afc3bb;margin:.6rem 0 .8rem}
#atlas5 .a5pair{display:flex;align-items:center;justify-content:space-between;gap:.35rem;color:#9c341a;margin-bottom:.45rem}
#atlas5 .a5pair b{font:600 clamp(1.25rem,5cqw,1.85rem)/1.12 ui-monospace,monospace;letter-spacing:.015em}
#atlas5 .a5pair span{display:grid;gap:.3rem;font-size:.875rem}
#atlas5 .a5pair span:last-child{text-align:right}
#atlas5 .a5pair i{display:block;flex:1 1 1rem;height:2px;background:#bc4624;max-width:4rem}
#atlas5 .a5sign{font-weight:650;font-size:.96rem}
#atlas5 .a5buttons{display:flex;gap:.5rem}
#atlas5 .a5key{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:center;gap:.2rem 1rem;font-size:.875rem}
#atlas5 .a5key span:before{content:'';display:inline-block;background:#00665f;height:.625rem;width:.625rem;border-radius:100%;margin-right:.35rem}
#atlas5 .a5key span:last-child:before{background:#bc4624;box-shadow:0 0 0 2px #faf8f1,0 0 0 3px #bc4624;margin-right:.5rem}
#atlas5 .a5point{cursor:pointer}
#atlas5 .a5point:hover{stroke:#bc4624;stroke-width:3}
#atlas5 .a5foot{font-size:.9rem;margin:.7rem 0;color:#405d57}
#atlas5 details{margin:.75rem 0 0;font-size:.91rem}
#atlas5 summary{cursor:pointer;font-weight:650;color:#00665f}
#atlas5 ol{font: .92rem/1.7 ui-monospace,monospace;padding-left:2.5rem}
@container (min-width:46rem){#atlas5 .a5body{grid-template-columns:minmax(0,1.65fr) minmax(18rem,1fr);gap:clamp(1rem,3cqw,3rem)}}
@container (max-width:45.99rem){#atlas5 .a5tools{display:contents}#atlas5 .a5head{order:-1}#atlas5 .a5body{gap:.55rem}#atlas5 .a5control{margin-bottom:.1rem}}
@container (max-width:19rem){#atlas5 .a5control{grid-template-columns:minmax(0,1fr)}}
@media(prefers-reduced-motion:no-preference){#atlas5 .a5trace{animation:a5draw .42s ease-out both}@keyframes a5draw{from{stroke-dasharray:1;stroke-dashoffset:1}to{stroke-dasharray:1;stroke-dashoffset:0}}}
</style>
<div class="a5body">
 <div class="a5plot">
  <svg viewBox="0 0 630 612" role="img" aria-labelledby="a5name a5desc" xmlns="http://www.w3.org/2000/svg"></svg>
  <div class="a5key"><span>32 endpoints · 16 edges</span><span>Selected pair</span></div>
 </div>
 <div class="a5tools">
  <div class="a5head">
   <div class="a5eyebrow">Positive seventeen A</div>
   <div class="a5title">Trace a pair of addresses</div>
   <div class="a5control">
    <label>Tile ordinal<select id="a5tile">${support.map(t => '<option value="'+t+'">'+t+'</option>').join('')}</select></label>
    <label>Edge<select id="a5edge"></select></label>
   </div>
  </div>
  <div class="a5read">
   <div class="a5stat" aria-live="polite" aria-atomic="true"></div>
   <div class="a5buttons"><button type="button" id="a5rotate">Turn cubes</button><button type="button" id="a5reset">Reset view</button></div>
   <p>Select an edge or tap a coloured point. The two large numbers are base-three addresses. The smaller numbers are their decimal indices.</p>
   <p class="a5axes"></p>
   <details><summary>All 16 edges and their signs</summary><p class="a5rule"></p><ol></ol></details>
  </div>
 </div>
</div>
<div class="a5foot">The five digits index a matrix. The cubes are a drawing aid and imply no physical dimensions. Values use the unscaled matrix.</div>`;
  const get = sel => root.querySelector(sel);
  const tile = get('#a5tile'), edge = get('#a5edge'), graph = get('svg');
  let turn = 0;
  // Slightly oblique axonometric view keeps all 27 points distinct.
  function point(n) {
    const d = [...word(n)].map(Number);
    const x = d[2 + turn]-1, y = d[2 + (turn+1)%3]-1, z = d[2 + (turn+2)%3]-1;
    return [105 + 210*d[1] + 35*x - 22*y, 108 + 204*d[0] + 11*x + 18*y - 44*z];
  }
  function draw() {
    const links = sets[tile.selectedIndex], ix = edge.selectedIndex;
    const {a,b,s} = links[ix];
    const vertices = seq(243, point), marked = new Map();
    links.forEach(({a,b},i) => {marked.set(a,i);marked.set(b,i);});
    const svg = ['<title id="a5name">Tile '+tile.value+' on 243 addresses</title>',
      '<desc id="a5desc">Rows group the first digit and columns the second. Each cube contains 27 points. Selected pair '+word(a)+' and '+word(b)+'. The full edge list follows the controls.</desc>'];
    const line = (i,j) => 'M'+vertices[i]+'L'+vertices[j];
    for(let c=0;c<9;c++) {
      const x=210*(c%3), y=204*Math.floor(c/3), base=c*27;
      const lit=links.some(e => Math.floor(e.a/27)===c || Math.floor(e.b/27)===c);
      const hull=[6,24,18,20,2,8].map(n=>vertices[base+n]).join(' ');
      svg.push('<polygon points="'+hull+'" fill="'+(lit?'#dcece3':'#eff0e8')+'"/>');
      let mesh='';
      for(let n=base;n<base+27;n++) {
        for(const k of [1,3,9]) if(Math.floor(n/k)%3<2) mesh+=line(n,n+k);
      }
      svg.push('<path d="'+mesh+'" fill="none" stroke="'+(lit?'#91b5a8':'#c8d5cd')+'" stroke-width="1.4"/>');
      svg.push('<text x="'+(x+10)+'" y="'+(y+33)+'" font-family="ui-monospace,monospace" font-size="25" font-weight="600" fill="'+(lit?'#00665f':'#536d67')+'">'+word(base).slice(0,2)+'</text>');
    }
    function arc(i) {
      const [x,y]=vertices[links[i].a], [u,v]=vertices[links[i].b];
      const bend=(i%8-3.5)*.033;
      return 'M'+x+','+y+'Q'+[(x+u)/2+(v-y)*bend,(y+v)/2-(u-x)*bend]+' '+[u,v];
    }
    for(let i=0;i<16;i++) if(i!==ix) svg.push('<path d="'+arc(i)+'" fill="none" stroke="#00665f" stroke-opacity=".54" stroke-width="2.35"/>');
    vertices.forEach(([x,y],n) => {
      if(!marked.has(n)) svg.push('<circle cx="'+x+'" cy="'+y+'" r="3.35" fill="#758d87"/>');
    });
    svg.push('<path d="'+arc(ix)+'" fill="none" stroke="#faf8f1" stroke-width="9"/>',
       '<path class="a5trace" d="'+arc(ix)+'" fill="none" stroke="#bc4624" stroke-width="5.3" pathLength="1"/>');
    marked.forEach((i,n) => {
      const [x,y]=vertices[n], active=i===ix;
      svg.push('<circle class="a5point" data-edge="'+i+'" cx="'+x+'" cy="'+y+'" r="'+(active?8:6.25)+'" fill="'+(active?'#bc4624':'#00665f')+'" stroke="#faf8f1" stroke-width="2"><title>'+word(n)+' ('+n+'), edge '+(i+1)+'</title></circle>');
      if(active) svg.push('<circle cx="'+x+'" cy="'+y+'" r="11" stroke="#bc4624" stroke-width="2" fill="none" pointer-events="none"/>');
    });
    graph.innerHTML=svg.join('');
    const badge = (n,role) => '<span><b>'+word(n)+'</b>'+role+' '+n+'</span>';
    get('.a5stat').innerHTML='<div class="a5pair">'+badge(a,'Row')+'<i></i>'+badge(b,'Column')+'</div>'+
      '<div class="a5sign">Entry '+sign(s)+' · Reverse entry '+sign(-s)+'</div><p>'+
      (degree[a]===1 && degree[b]===1 ? 'This pair is isolated across all 17 tiles.' :
      'Across all 17 tiles, address '+a+' has degree '+degree[a]+' and address '+b+' has degree '+degree[b]+'.')+'</p>';
    get('.a5axes').textContent='The first two digits label each cube. Inside it, digits '+[0,1,2].map(i=>3+(i+turn)%3).join(', ').replace(/, (\d)$/,' and $1')+' increase down-right, down-left and upwards, respectively.';
  }
  function chooseTile() {
    const links=sets[tile.selectedIndex];
    edge.innerHTML=links.map(({a,b},i)=>'<option value="'+i+'">'+a+' · '+b+'</option>').join('');
    edge.selectedIndex=tile.selectedIndex===0 ? links.findIndex(e=>e.a===36&&e.b===85) : 0;
    get('.a5rule').textContent='Tile '+tile.value+' ('+word(Number(tile.value))+' in base three) uses the digit pairs '+[...word(Number(tile.value))].map(d=>pairs[d]).join(', ')+'. Read from row to column. Each descending digit pair reverses the sign, starting at +1.';
    get('ol').innerHTML=links.map(({a,b,s})=>'<li>'+word(a)+' ('+a+') → '+word(b)+' ('+b+') · '+sign(s)+'</li>').join('');
    draw();
  }
  tile.addEventListener('change',chooseTile);
  edge.addEventListener('change',draw);
  graph.addEventListener('click',e=>{
    const p=e.target.closest('[data-edge]');
    if(p){edge.selectedIndex=Number(p.dataset.edge);draw();}
  });
  get('#a5rotate').addEventListener('click',()=>{turn=(turn+1)%3;draw();});
  get('#a5reset').addEventListener('click',()=>{tile.selectedIndex=0;turn=0;chooseTile();});
  chooseTile();
})();
