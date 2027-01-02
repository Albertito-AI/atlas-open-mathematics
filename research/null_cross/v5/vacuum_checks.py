"""Independent tests of the vacuum bounds in Five Spheres V.
Run with Python, mpmath and SymPy. No external services or data.
The alternation systems are solved numerically, not by interval arithmetic.
"""
from mpmath import mp
import sympy as sy

mp.dps = 80

def symbolic():
    x,t,s = sy.symbols('x t s', positive=True)
    def functional(p):
        return (p - 4*sy.diff(p,x) - 4*sy.diff(p,x,2)).subs(x,1)
    assert sy.simplify(functional(sy.sqrt(1-t*x)) - (1-t)**(-sy.Rational(3,2))) == 0
    for n in range(13):
        a = (-1)**n*sy.binomial(sy.Rational(1,2),n)
        b = (-1)**n*sy.binomial(-sy.Rational(3,2),n)
        assert sy.cancel(b/a) == functional(x**n) == 1-4*n*n
        if not n:
            continue
        P = sy.chebyshevt(n,2*x/s-1)
        assert sy.cancel(2/(1-functional(P.subs(s,1)))) == sy.Rational(3,4*n*n*(2*n*n+1))
        if n in (1,2):
            expected = s/(3+s) if n == 1 else s**2/(60-12*s)
            assert sy.cancel(2/(1-functional(P))-expected)==0
    print('PASS  Symbolic kernel identity, coefficient ratios and speed limit to order 12.')
    print('PASS  Both low-order width formulae.')

def nodes(n,s):
    return [s*(1-mp.cos(mp.pi*j/n))/2 for j in range(n+1)]

def width(n,s):
    p=lambda x: mp.chebyt(n,2*x/s-1)
    return 2/(1-p(1)+4*mp.diff(p,1)+4*mp.diff(p,1,2))

def epochs(X,T):
    # Optional last None denotes the first derivative at the present.
    A=mp.matrix([[mp.sqrt(1-t*x) if t is not None else -x/2 for x in X] for t in T])
    v=mp.matrix([(1-t)**(-mp.mpf('1.5')) if t is not None else mp.mpf('1.5') for t in T])
    return A,v

def check_grids():
    for sval in ('0.06','0.75','0.999'):
        s=mp.mpf(sval)
        for n in range(1,7):
            X=nodes(n,s)
            A=mp.matrix([[x**k for x in X] for k in range(n+1)])
            v=mp.matrix([1-4*k*k for k in range(n+1)])
            w=mp.lu_solve(A,v)
            d=2/(1+mp.norm(w,1))
            assert abs(d/width(n,s)-1)<mp.mpf('1e-65')
            assert all(mp.sign(w[j])==(-1)**(n-j+1) for j in range(n+1))
            low=mp.matrix([d*max(0,u) for u in w])
            high=mp.matrix([d*max(0,-u) for u in w])
            assert abs(sum(low)-1)+abs(sum(high)+d-1)<mp.mpf('1e-65')
            assert mp.norm(A*low-A*high-d*v,mp.inf)<mp.mpf('1e-65')
            T=[mp.mpf(i-n)/n for i in range(n+1)]
            B,b=epochs(X,T)
            z=mp.lu_solve(B,b)
            assert mp.sign(mp.det(B))==(-1)**n
            assert all(mp.sign(z[j])==mp.sign(w[j]) for j in range(n+1))
            assert abs(sum(z)-1)<mp.mpf('1e-60')
            for i in range(n):
                U=T[:]
                U[i]+=(T[i+1]-T[i])/3
                C,c=epochs(X,U)
                y=mp.lu_solve(C,c)
                assert all(abs(u)>abs(v0) for u,v0 in zip(y,z))
    print('PASS  18 moment pairs, 18 finite epoch matrices and 63 single-epoch moves.')

def design(T,s):
    n=len(T)-1
    signs=mp.matrix([(-1)**(n-j+1) for j in range(n+1)])
    def system(*interior, report=False):
        X=[mp.mpf(0),*interior,s]
        A,v=epochs(X,T)
        b=mp.lu_solve(A.T,signs)
        def deriv(x):
            return mp.fsum(b[i]*(-t/(2*mp.sqrt(1-t*x)) if t is not None else -mp.mpf('.5'))
                           for i,t in enumerate(T))
        if report:
            assert all(X[i]<X[i+1] for i in range(n))
            w=mp.lu_solve(A,v)
            assert all(mp.sign(w[j])==signs[j] for j in range(n+1))
            assert mp.norm(A.T*b-signs,mp.inf)<mp.mpf('1e-60')
            assert max(abs(deriv(x)) for x in interior)<mp.mpf('1e-45')
            assert abs(mp.fdot(b,v)-mp.norm(w,1))<mp.mpf('1e-55')
            print('  nodes:',', '.join(mp.nstr(x,16) for x in X))
            print('  dual and primal norm:',mp.nstr(mp.norm(w,1),22))
            return 2/(1+mp.norm(w,1))
        return tuple(deriv(x) for x in interior)
    # Continuation from an almost confluent design.
    orig=T[:]
    roots=nodes(n,s)[1:-1]
    for factor in ('.025','.10','.25','.50','.75','1'):
        T=[t*mp.mpf(factor) if t is not None else None for t in orig]
        roots=list(mp.findroot(system,tuple(roots),tol=mp.mpf('1e-57'),maxsteps=45))
    return system(*roots,report=True)

def bracket():
    s=mp.mpf('.75')
    T=[1-(1+mp.mpf(z))**2 for z in ('1.5','1','.6','.3','.1','0')]
    print('Numerical estimates for s=3/4, five specified distances.')
    print('Later schedule, with derivative at the present:')
    left=design(T[1:]+[None],s)
    print('Earlier schedule, with all times distinct:')
    right=design(T,s)
    jet=width(5,s)
    # Compare the separate example in distance_results.txt to the upper bound.
    demo=mp.mpf('0.00026880577633734')
    assert jet<left<right and 0<demo<right
    for label,value in (('W5',jet),('left',left),('example',demo),('right',right)):
        print('  '+label+':',mp.nstr(value,22))
    print('PASS  Primal and dual values agree. These decimals are not rigorous enclosures.')

if __name__=='__main__':
    symbolic()
    check_grids()
    bracket()
