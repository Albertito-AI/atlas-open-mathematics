// Tan Rank Lab | Recompute the two finite steps for the proposed 15-term bound.
// Plain JavaScript. Run "node replay.js" or post "start" to a dedicated Worker.
// The computation uses the omitted-digit convention throughout.
(() => {
  'use strict';

  const list = (n, fn) => Array.from({length:n}, (_,i) => fn(i));
  const word = (x, length) => list(length, i => Math.floor(x / 3**(length-1-i)) % 3);

  // In each position the omitted digit must differ from the row digit.
  // This relation is symmetric, so rows[t] is also the list of tiles touching t.
  function incidence(length) {
    const n = 3**length;
    const words = list(n, i => word(i, length));
    const rows = words.map(t => {
      const hit = [];
      words.forEach((r, i) => { if (r.every((v, j) => v !== t[j])) hit.push(i); });
      if (hit.length !== 2**length) throw Error('Wrong tile size');
      return hit;
    });
    return {words, rows, n};
  }

  function prefix(a, b, c, blockSize) {
    return [...a, ...b.map(t => t+blockSize), ...c.map(t => t+2*blockSize)];
  }

  // If only one tile touches a row, the row points into a single column.
  // The three digits (row, omission, column) always add up to 3.
  function forcedRows(tiles, {n, rows}) {
    const degree = new Uint8Array(n), column = new Uint16Array(n);
    for (const t of tiles) for (const r of rows[t]) {
      degree[r]++;
      column[r] = 3*(n-1)/2 - t - r;
    }
    const counts = new Uint16Array(n);
    let missing = 0, repeats = 0, largest = 0;
    for (let r=0; r<n; r++) {
      if (degree[r] === 0) missing++;
      if (degree[r] === 1) {
        const x = column[r];
        if (x >= n) throw Error('Invalid forced column');
        if (++counts[x] > 1) repeats++;
        largest = Math.max(largest, counts[x]);
      }
    }
    return {missing, loss:missing+repeats, largest};
  }

  // Count uncovered positions up to a cap of two. All masks fit in 27 bits.
  const all = (1<<27)-1;
  const mask = rows => rows.reduce((m, r) => m | (1<<r), 0);
  const holes = x => x === 0 ? 0 : (x & (x-1)) === 0 ? 1 : 2;

  // First finite step. Eight four-digit tiles with at least 80 covered
  // rows must split as 3+3+2. Each 3+2 projection needs five distinct tails.
  function slice(three, four) {
    const masks = three.rows.map(mask);
    const missed = ts => holes(all & ~ts.reduce((m,t) => m | masks[t], 0));
    const groups = new Map();
    const fiveSets = [0,0];
    function choose(ts, next) {
      if (ts.length < 5) {
        for (let i=next; i<27; i++) choose([...ts,i], i+1);
        return;
      }
      const miss = missed(ts);
      if (miss > 1) return;
      fiveSets[miss]++;
      // Mark each possible two-tail group C, retaining the other three as A.
      for (let i=0; i<4; i++) for (let j=i+1; j<5; j++) {
        const c = [ts[i],ts[j]], key = 27*c[0]+c[1];
        if (!groups.has(key)) groups.set(key, {c, parts:[]});
        groups.get(key).parts.push({a:ts.filter(t => !c.includes(t)), miss});
      }
    }
    choose([], 0);
    let sliceCases = 0, sliceFull = 0, minForced = Infinity;
    for (const {c,parts} of groups.values()) {
      for (let i=0; i<parts.length; i++) for (let j=i; j<parts.length; j++) {
        const {a,miss:ma} = parts[i], {a:b,miss:mb} = parts[j];
        const missing = ma+mb+missed([...a,...b]);
        if (missing > 1) continue;
        const tiles = prefix(a,b,c,27), stats = forcedRows(tiles,four);
        if (stats.missing !== missing) throw Error('Four-digit coverage mismatch');
        sliceCases++;
        if (!missing) sliceFull++;
        minForced = Math.min(minForced, stats.largest);
        if (stats.largest < 4) throw Error('Inspect four-digit omissions ' + tiles);
      }
    }
    if (!sliceCases) throw Error('Empty slice enumeration');
    return {fiveSets,sliceCases,sliceFull,minForced};
  }

  function permutations(xs) {
    if (!xs.length) return [[]];
    return xs.flatMap(x => permutations(xs.filter(y => y !== x)).map(ys => [x,...ys]));
  }

  // Enumerate every coordinate permutation and every independent renaming
  // of the three symbols in each coordinate. Each is an invertible map.
  function symmetries(words) {
    const maps = [], labels = permutations([0,1,2]);
    for (const p of permutations([0,1,2,3])) {
      for (const a of labels) for (const b of labels)
      for (const c of labels) for (const d of labels) {
        maps.push(Uint8Array.from(words, w =>
          27*a[w[p[0]]] + 9*b[w[p[1]]] + 3*c[w[p[2]]] + d[w[p[3]]]));
      }
    }
    return maps;
  }

  // A lossless base-81 key indexes one bit per sorted four-set.
  const key4 = (a,b,c,d) => ((a*81+b)*81+c)*81+d;
  function representatives(four, progress) {
    const maps = symmetries(four.words);
    const seen = new Uint8Array(Math.ceil(81**4 / 8));
    let fourSets = 0, marked = 0;
    const reps = [];
    for (let i=0; i<78; i++) {
      for (let j=i+1; j<79; j++) for (let k=j+1; k<80; k++) for (let l=k+1; l<81; l++) {
        fourSets++;
        const key = key4(i,j,k,l);
        if (seen[key>>>3] & (1<<(key&7))) continue;
        reps.push([i,j,k,l]);
        for (const map of maps) {
          let a=map[i], b=map[j], c=map[k], d=map[l];
          // Sort four entries by sorting the pairs, then minima, maxima and middle.
          if (a>b) [a,b]=[b,a];
          if (c>d) [c,d]=[d,c];
          if (a>c) [a,c]=[c,a];
          if (b>d) [b,d]=[d,b];
          if (b>c) [b,c]=[c,b];
          const id = key4(a,b,c,d), bit = 1<<(id&7);
          if (!(seen[id>>>3] & bit)) { seen[id>>>3] |= bit; marked++; }
        }
      }
      progress('symmetry',i+1,78);
    }
    if (marked !== fourSets || !fourSets) throw Error('Incomplete symmetry enumeration');
    return {reps,fourSets};
  }

  // One 27-bit mask for each third of the 81 row tails.
  function blocks(rows) {
    return [0,1,2].map(k => Int32Array.from(rows, hit =>
      mask(hit.filter(r => Math.floor(r/27) === k).map(r => r%27))));
  }

  // For fixed C, generate every five-set A for which A+C misses at most one row.
  // At an uncovered row, branch on the FIRST eligible tile of the final A
  // touching that row. Later branches exclude all earlier choices for this
  // row, so no set appears twice. There is one additional branch that leaves
  // this row uncovered and excludes ALL its potential covering tiles.
  function completions(c, rows, [x,y,z]) {
    const options = [], selected = [], blocked = new Uint8Array(81);
    // C is not blocked. Identical tails in different blocks are allowed.
    function save(miss) {
      let u=0, v=0, w=0;
      for (const t of selected) {u|=x[t]; v|=y[t]; w|=z[t];}
      options.push({words:selected.slice(),u,v,w,miss});
    }
    // If all required rows have been covered already, finish in sorted order.
    function fill(next, miss) {
      if (selected.length === 5) {save(miss); return;}
      for (let t=next; t<81; t++) if (!blocked[t]) {
        selected.push(t);
        fill(t+1, miss);
        selected.pop();
      }
    }
    function visit(u,v,w,miss) {
      if (selected.length === 5) {
        const gaps = miss + holes(u)+holes(v)+holes(w);
        if (gaps <= 1) save(gaps);
        return;
      }
      if (!(u|v|w)) {fill(0,miss); return;}
      // Pick the highest remaining row in the first non-empty block.
      const r = u ? 31-Math.clz32(u) : v ? 58-Math.clz32(v) : 85-Math.clz32(w);
      const depth = selected.length+miss+1;  // missing a row also descends a level
      for (const t of rows[r]) if (!blocked[t]) {
        blocked[t] = depth;
        selected.push(t);
        visit(u & ~x[t],v & ~y[t],w & ~z[t],miss);
        selected.pop();
      }
      if (!miss) {
        const bit = 1 << (r%27);
        visit(r<27 ? u & ~bit : u, r>=27 && r<54 ? v & ~bit : v,
              r>=54 ? w & ~bit : w, 1);
      }
      for (const t of rows[r]) if (blocked[t] === depth) blocked[t] = 0;
    }
    let u=all, v=all, w=all;
    for (const t of c) {u&=~x[t]; v&=~y[t]; w&=~z[t];}
    visit(u,v,w,0);
    return options;
  }

  // Second finite step. For every representative C, the same list can serve
  // as A or B. Test all unordered pairs, including identical sets.
  function cover(four, five, reps, progress) {
    const masks = blocks(four.rows);
    const options = [0,0], cases = [0,0], minLoss = [Infinity,Infinity];
    for (let k=0; k<reps.length; k++) {
      const c = reps[k], parts = completions(c,four.rows,masks);
      for (const a of parts) options[a.miss]++;
      for (let i=0; i<parts.length; i++) for (let j=i; j<parts.length; j++) {
        const a=parts[i], b=parts[j];
        if (a.miss+b.miss>1) continue;
        const missing = a.miss+b.miss + holes(all & ~(a.u|b.u)) +
                        holes(all & ~(a.v|b.v)) + holes(all & ~(a.w|b.w));
        if (missing > 1) continue;
        const tiles = prefix(a.words,b.words,c,81), stats = forcedRows(tiles,five);
        if (stats.missing !== missing) throw Error('Five-digit coverage mismatch');
        if (stats.loss < 2) throw Error('Inspect five-digit omissions ' + tiles);
        cases[missing]++;
        minLoss[missing] = Math.min(minLoss[missing],stats.loss);
      }
      progress('cover',k+1,reps.length);
    }
    if (!cases[0] || !cases[1]) throw Error('Empty coverage enumeration');
    return {options,cases,minLoss};
  }

  function verify(progress) {
    progress('slice',0,1);
    const three = incidence(3), four = incidence(4), five = incidence(5);
    const first = slice(three,four);
    progress('slice',1,1);
    progress('symmetry',0,78);
    const {reps,fourSets} = representatives(four,progress);
    progress('cover',0,reps.length);
    const second = cover(four,five,reps,progress);
    return {type:'result',...first,fourSets,representatives:reps.length,...second};
  }

  if (typeof self !== 'undefined' && typeof document === 'undefined') {
    self.onmessage = e => {
      if (e.data !== 'start') return;
      try {
        const result = verify((phase,done,total) => self.postMessage({type:'progress',phase,done,total}));
        self.postMessage(result);
      } catch (error) {
        self.postMessage({type:'error',message:String(error.message || error)});
      }
    };
  } else if (typeof process !== 'undefined' && process.versions && process.versions.node) {
    console.log(JSON.stringify(verify(() => {})));
  }
})();
