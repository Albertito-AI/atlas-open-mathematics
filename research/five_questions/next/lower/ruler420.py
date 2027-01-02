"""Exact controls for a two-energy bound. Python 3.10+, standard library."""
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
from random import Random


def algebra():
    for vector, expected in [
        ((9,7,3,11,5,14,16), F(65,27)),
        ((541,427,162,615,288,893,1000), F(472313933,195130697))
    ]:
        p,c,d,u,v,weight = [F(t,vector[-1]) for t in vector[:-1]]
        B = -2*p + weight*2*(c+d)+(1-weight)*(2*v-u*u+v*v)
        R = -2*weight*d+2*(1-weight)*(u-v)
        K = weight*(c*c+d*d)+(1-weight)*v*v
        T = p*p
        result = (2*p-F(1,2)+min(0,B)+min(0,R)/2)/max(K,2*T/3)
        assert result==expected
        print('Certified coefficient',result)


def occurrences(A,x):
    distances=Counter(abs(z-x) for z in A if z!=x)
    return {(r,j) for r,v in distances.items() for j in range(1,v+1)}


def check(A):
    n,L=len(A),max(A)
    q=(n-1)//2
    internal=sorted(set(A)-{0,L})
    rows=[occurrences(A,x) for x in internal]
    if any(len(r&s)>n-1-q for r,s in combinations(rows,2)):
        return False
    sums=Counter(y+z for y in A for z in A)
    diffs=Counter(y-z for y in A for z in A if z!=y)
    assert max(sums.values())<=n-q and max(diffs.values())<=n-q
    counts['valid']+=1
    for w in (1,2,3,5):
        for t in range(0,L//2+1,w):
            a=L//2-t
            g=L-2*a
            P=set(range(-a,1))|set(range(g,g+a+1))
            C=P & {-p for p in P}
            U=P-C
            K,T=len(C),len(U)
            assert K == (2*a+1 if g==0 else 1+2*max(0,a-g+1))
            assert 2*K+3*T<=2*L+4
            edges={0,a,-a,g,-g,g+a,-g-a}
            A0={z-a for z in A if z-a in P and min(abs(z-a-j) for j in edges)>2*w}
            centres=[x-a for x in internal if 2*x<=L and 2*t<=L-2*x<2*(t+w)]
            if not centres: continue
            m=len(centres)
            counts['groups']+=1
            N,b=len(A0),len(A0&C)
            counts['both classes, multiple centres']+=int(m>1 and 0<b<N)
            rsum=0
            hits1,hits2=Counter(),Counter()
            for x in centres:
                assert -w<=x<=0 and x not in A0
                for z in A0:
                    region=C if z in C else U
                    assert z-x in region and z-2*x in region
                row=occurrences(A0,x)
                image={2*x-z for z in A0}
                r=len(A0&image)
                rsum+=r
                assert r<=n-q
                assert len(image&C)==b and len(image&U)==0
                assert sum(j==2 for v,j in row)*2==r
                assert sum(v in C for v,j in row)==b
                assert all(v in C for v,j in row if j==2)
                assert all(v in C or v in U or -v in U for v,j in row)
                hits1.update(row)
                hits2.update(image)
            E1=sum(v*v for v in hits1.values())
            E2=sum(v*v for v in hits2.values())
            assert E1 <= m*N+m*(m-1)*(n-1-q)
            assert E2 <= m*N+m*(m-1)*(n-q)
            assert 256*E1 >= m*m*(288*N+32*b-81*T-58*K)-m*96*rsum
            assert 256*E2 >= m*m*(288*N-224*b-81*T-25*K)+m*192*rsum
            assert 10**6*(893*E1+107*E2)>=m*m*(1082000000*N-9067*b-292681000*T-195130697*K)-m*219354000*rsum
    return True


if __name__=='__main__':
    counts=Counter()
    algebra()
    for L in range(3,15):
        for n in range(4,L+2):
            for inner in combinations(range(1,L),n-2):
                check((0,*inner,L))
    print('All valid through span 14',dict(counts))
    counts.clear()
    rng=Random(41601)
    for i in range(20):
        check((0,*rng.sample(range(1,251),48),251))
    print('Valid among 20 random controls of 50 marks in span 251',dict(counts))
