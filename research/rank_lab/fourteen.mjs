// Tan Rank Lab · R06-S14 · independent finite enumeration, Node 18+.
// The tile index is its OMITTED ternary word here, not the ordinal used by signed.py.
"use strict";

function check(condition, note) {
  if (!condition) throw new Error(note);
}

function* choose(source, k, start = 0, prefix = []) {
  if (k === 0) {
    yield prefix;
    return;
  }
  for (let i = start; i <= source.length - k; i++) {
    yield* choose(source, k - 1, i + 1, prefix.concat(source[i]));
  }
}

const range = n => Array.from({length: n}, (_, i) => i);
const word = (x, m) => x.toString(3).padStart(m, "0");
const active = (r, t) => [...r].every((d, i) => d !== t[i]);
const column = (r, t) => [...r].map((d, i) => 3 - Number(d) - Number(t[i])).join("");
const key = xs => [...xs].sort((a, b) => a - b).join(",");

// 27 bits fit without using the sign bit of a JS bitwise operator.
const triples = range(27);
const masks = triples.map(t => triples.reduce((m, r) =>
  active(word(r, 3), word(t, 3)) ? m | (1 << r) : m, 0));
function missed(tiles) {
  let b = ((1 << 27) - 1) ^ tiles.reduce((m, t) => m | masks[t], 0);
  let n = 0;
  while (b) {
    b &= b - 1;
    n++;
  }
  return n;
}

// Fix frequencies (3,3,2) with the two-element group last.
// Each of the two size-five projections must miss at most one row.
// Index every possible choice of the common pair, even if the intersection is larger.
const byPair = new Map();
let examined = 0, complete = 0, almost = 0;
for (const five of choose(triples, 5)) {
  examined++;
  const holes = missed(five);
  if (holes > 1) continue;
  if (holes) almost++;
  else complete++;
  for (const pair of choose(five, 2)) {
    const index = key(pair);
    if (!byPair.has(index)) byPair.set(index, []);
    byPair.get(index).push({holes, rest: five.filter(t => !pair.includes(t))});
  }
}
check(examined === 80730 && complete === 54 && almost === 648, "three-axis counts");
const covers = new Set();
for (const [index, records] of byPair) {
  const pair = index.split(",").map(Number);
  for (const A of records) for (const B of records) {
    if (A.holes + B.holes + missed(A.rest.concat(B.rest)) > 1) continue;
    const tiles = A.rest.concat(B.rest.map(t => 27 + t), pair.map(t => 54 + t));
    check(new Set(tiles).size === 8, "duplicate word");
    covers.add(key(tiles));
  }
}
check(covers.size === 324, "fixed first-coordinate counts");

const labelled = new Set();
for (const item of covers) {
  const tiles = item.split(",").map(Number);
  for (let shift = 0; shift < 3; shift++) {
    labelled.add(key(tiles.map(t => (t + 27 * shift) % 81)));
  }
}
check(labelled.size === 972, "labelled count");

// Check every labelled case without relying on the optional symmetry check.
const rows = range(81).map(r => word(r, 4));
function inspect(item) {
  const tiles = item.split(",").map(t => word(Number(t), 4));
  const forced = new Map();
  for (const r of rows) {
    const hit = tiles.filter(t => active(r, t));
    check(hit.length >= 1, "an incomplete eight-tile cover survives");
    if (hit.length !== 1) continue;
    const c = column(r, hit[0]);
    if (!forced.has(c)) forced.set(c, []);
    forced.get(c).push(r);
  }
  const heavy = [...forced].filter(([, rs]) => rs.length >= 4);
  check(heavy.length === 1 && heavy[0][1].length === 4, "four-row obstruction");
  return heavy[0];
}
for (const item of labelled) inspect(item);
const sample = "10,12,26,44,46,48,54,58";
check(labelled.has(sample), "representative absent");
const [col, forced] = inspect(sample);
check(col === "2022" && forced.join(",") === "0101,0110,1201,1210", "representative mismatch");

// Adjacent digit swaps in each coordinate and adjacent coordinate swaps
// generate all independent alphabet relabellings and coordinate permutations.
const orbit = new Set([sample]);
const pending = [sample];
function add(tiles) {
  const item = key(tiles);
  check(labelled.has(item), "label enumeration missed an orbit member");
  if (orbit.has(item)) return;
  orbit.add(item);
  pending.push(item);
}
while (pending.length) {
  const tiles = pending.pop().split(",").map(Number);
  for (const p of [1, 3, 9, 27]) {
    for (const j of [0, 1]) add(tiles.map(t => {
      const d = Math.floor(t / p) % 3;
      return t + p * (Number(d === j) - Number(d === j + 1));
    }));
    if (p < 27) add(tiles.map(t => t + 2 * p *
      (Math.floor(t / p) % 3 - Math.floor(t / (3 * p)) % 3)));
  }
}
check(orbit.size === labelled.size, "more than one orbit");
console.log("Three axes. Checked", examined, "full", complete, "missing one", almost);
console.log("Four axes. Fixed 3,3,2", covers.size, "labelled", labelled.size, "orbit", orbit.size);
console.log("Example. Rows", forced.join(" "), "all force column", col);
console.log("Four forced rows verified for every labelled case.");


// Sharpness for the two-block subproblem. Each selected pivot has
// modulus one and is alone in its current row or column. The paired
// submatrix therefore has determinant plus or minus one by expansion.
const M=rows.map(r=>{
 let row=Array(162).fill(0);
 for(const t of sample.split(',').map(Number)){
   const u=word(t,4);
   if(!active(r,u)) continue;
   const c=column(r,u);
   const b=[10,26,54].includes(t)?0:81;
   check(!row[b+parseInt(c,3)], "unexpected overlap");
   row[b+parseInt(c,3)]=[...r].reduce((v,x,i)=>v*(x>c[i]?-1:1),1);
 }
 return row;
});
function singleton(axis,opposite,transpose){
 for(const i of axis) {
 const hits=[...opposite].filter(j=>transpose ? M[j][i]: M[i][j]);
 if(hits.length===1)return transpose?[hits[0],i]:[i,hits[0]];
 }
}
const allRows=new Set(range(81)), allCols=new Set(range(162));
let pairs=[];
while(true){
 const one=singleton(allRows,allCols,false)||singleton(allCols,allRows,true);
 if(!one) break;
 const [r,c]=one;
 check(Math.abs(M[r][c]) === 1, "pivot is not a unit");
 allRows.delete(r);allCols.delete(c);pairs.push(one);
}
check(pairs.length === 79, "no sharpness certificate");
console.log("Two-block witness. Unit pivots",pairs.length);