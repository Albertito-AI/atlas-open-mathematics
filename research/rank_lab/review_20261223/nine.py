"""Independent first-stage nine-word slice check, Python 3.10+.
Seed 20261223. No random choices.
"""
import itertools as it
def norm(col):
    d={}
    return tuple(d.setdefault(x,len(d)) for x in col)
words=list(it.product(range(3),repeat=4))
def adjacent(s,t):
    return all(x!=y for x,y in zip(s,t))
cover=[sum(1<<i for i,t in enumerate(words) if adjacent(s,t)) for s in words]
full=(1<<81)-1
pairs=list(it.combinations(range(81),2))
seen=[0]*81
contains=[0]*81
for i,(a,b) in enumerate(pairs):
    contains[a]|=1<<i
    contains[b]|=1<<i
    g=cover[a]|cover[b]
    while g:
        q=g&-g
        seen[q.bit_length()-1]|=1<<i
        g-=q

def generate(gaps, left, available, ending, prefix):
    if left==2:
        while gaps and ending:
            q=gaps&-gaps
            ending &= seen[q.bit_length()-1]
            gaps-=q
        while ending:
            q=ending&-ending
            yield prefix+pairs[q.bit_length()-1]
            ending-=q
        return
    # If covered already, all remaining tiles are possible.
    x=available if not gaps else (cover[(gaps&-gaps).bit_length()-1]&available)
    while x:
        q=x&-x
        t=q.bit_length()-1
        x-=q
        available-=q
        ending &= ~contains[t]
        yield from generate(gaps & ~cover[t],left-1,available,ending,prefix+(t,))

def clean(C,A):
    one=any_=0
    for t in C+A:
        m=cover[t]
        one=(one^m)&~(any_&m)
        any_|=m
    for group in (C,A):
        used=0
        for t in group:
            x=one&cover[t]
            while x:
                r=x&-x
                x-=r
                bit=1<<(121-t-r.bit_length())
                if used&bit: return False
                used|=bit
    return True

def representatives(k):
    cols=sorted({norm(c) for c in it.product(range(3), repeat=k)})
    known=set()
    for s in it.combinations_with_replacement(cols,4):
        if s in known or len(set(zip(*s)))<k: continue
        known.update(tuple(sorted(norm(c[i] for i in p) for c in s)) for p in it.permutations(range(k)))
        yield tuple(words.index(w) for w in zip(*s))

def canon(C):
    # Every minimum contains zero. Map each possible anchor there.
    best = C
    for t in C:
        for order in it.permutations(range(4)):
            for sign in it.product((1,-1),repeat=4):
                v=tuple(sorted(sum(((words[x][j]-words[t][j])*s%3)*3**i
                                   for i,(j,s) in enumerate(zip(order,sign))) for x in C))
                best=min(best,v)
    return best

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Do not use -O')
    out=open("seeds.dat","w")
    for k in (4,3,2):
        n=survivors=shared=kept_shared=0
        for C in representatives(k):
            C=canon(C)
            gaps=full
            for t in C: gaps &= ~cover[t]
            for A in generate(gaps,9-k,full,(1<<len(pairs))-1,()):
                n+=1
                shared+=bool(set(A)&set(C))
                if clean(C,A):
                    print(k,*C,*sorted(A),file=out)
                    survivors+=1
                    kept_shared+=bool(set(A)&set(C))
        print(9-k,7,k,n,shared,survivors,kept_shared,flush=True)


    out.close()
