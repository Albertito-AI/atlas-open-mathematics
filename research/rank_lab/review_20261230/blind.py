import random, sys
from collections import Counter,defaultdict
from itertools import product
random.seed(20261230)
def idx(w):return sum(x*y for x,y in zip(w,[81,27,9,3,1]))
def edges(w):
 for r in product(*[sorted({0,1,2}-{x}) for x in w]):
  yield idx(r),1<<idx([3-x-y for x,y in zip(r,w)])
E=[list(edges(w)) for w in product(range(3),repeat=5)]
def graph(S):
 assert len(set(S))==len(S)==16
 A=[0]*243
 for s in S:
  for i,b in E[s]: A[i]|=b
 assert sum(x.bit_count() for x in A)==512
 return A
def peel(A,defer=False):
 left=dict(enumerate(A));hist=[];piv=[]
 while True:
  d=defaultdict(list)
  for i,x in left.items():
   if x.bit_count()==1:d[x].append(i)
  if not d:break
  hist.append((sum(len(v)//2 for v in d.values()),sum(len(v)>1 for v in d.values()),sum(len(v)-1 for v in d.values())))
  cols=0
  for b,v in d.items():
   if defer and len(v)>1:continue
   piv.append((v[0],b));del left[v[0]];cols|=b
  if not cols:break
  left={i:x&~cols for i,x in left.items()}
 zeros=[i for i,x in left.items() if not x]
 if len(zeros)<2:return hist,None
 r=zeros[:2];mask=A[r[0]]|A[r[1]]
 for i,b in reversed(piv):
  if mask&b:r.append(i);mask|=A[i]
 return hist,r
def bits(x):
 while x:
  b=x&-x;yield b;x-=b
def small(A,k=6):
 # Minimal witness has one connected deficient component or two disjoint ones.
 d=defaultdict(list)
 for i,x in enumerate(A):
  if x.bit_count()<=k-2:d[x].append(i)
 z=d.pop(0,[])
 if len(z)>=2:return z[:2]
 singles=[(0,z)] if z else []
 layers=[set() for _ in range(k-1)];inc=defaultdict(set)
 for x in d:
  layers[x.bit_count()].add(x)
  if x.bit_count()>1:
   for b in bits(x):inc[b].add(x)
 best=None
 for c in range(1,k-1):
  if best and c+2>=len(best):break
  for C in sorted(layers[c]):
   rows=[];s=C
   while s:
    if s in d:rows.extend(d[s])
    s=(s-1)&C
   if len(rows)>=c+2:return rows[:c+2]
   if len(rows)==c+1:
    for D,other in singles:
     if not C&D and len(other)+len(rows)<=k:
      if not best or len(best)>len(other)+len(rows):best=other+rows
      break
    if best and len(best)==c+2:return best
    singles.append((C,rows))
  if c<k-2 and (not best or len(best)>c+3):
   for C in layers[c]:
    for b in bits(C):
     for x in inc.get(b,()):
      u=C|x
      if u!=C and u.bit_count()<=k-2:layers[u.bit_count()].add(u)
 return best
def verify(A,r):
 m=0
 for i in r:m|=A[i]
 assert m.bit_count()<=len(set(r))-2
 return [b.bit_length()-1 for b in bits(m)]

# Report deterministic counts only. Input contains one support per line.
assert __debug__
ct=Counter()
verified=0
for line in open(sys.argv[1]):
    A=graph(list(map(int,line.split())))
    hist,rows=peel(A)
    assert rows
    verify(A,rows)
    verified+=1
    r=small(A)
    if r: verify(A,r)
    ct[len(r) if r else 0]+=1
print("Verified original deficiencies of at least two",verified)
print("Through six rows (0 denotes miss)",sorted(ct.items()))
