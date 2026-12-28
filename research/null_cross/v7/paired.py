"""Two distance bins, a compensated relative mode and two independent drag roots.
Speed shells. Numerical diagnostics only. All lengths in units c/H0.
"""
import mpmath as m
from functools import lru_cache
m.mp.dps=97
D=m.mpf
B,R=D('.05'),D('.00009')
alpha=1-B-R
s=D('1e-8')
x=tuple(s*(2*j+1)/12 for j in range(6))
zlist=[0,D('.5'),D('1.5')]
def fmt(v):return m.nstr(v,16)
def w(z):return D('.002')*(1+z)**3/675*(D('.0002') if 7<z<1050 else 1)
def cs(a):return 1/m.sqrt(3*(1+675*a))
def kernel(a):return tuple(m.sqrt(a*a+(1-a*a)*y)-a**4 for y in x)
def base(a):return R+B*a+alpha*a**4
def Q(a,p):return base(a)+m.fdot(kernel(a),p)
def qi(p):return (1+R-3*alpha+m.fdot([3+y for y in x],p))/2
def iz(z,p):
    a=1/(1+z)
    return a*a/m.sqrt(Q(a,p))
@lru_cache(None)
def rule(n):
    a,b=m.gauss_quadrature(n,'legendre')
    return tuple(zip(a,b))
def mesh(knots,n):
    for l,r in zip(knots,knots[1:]):
        for y,v in rule(n):yield l+(r-l)*(1+y)/2,(r-l)*v/2
def drag(p,n):
    R0=m.fsum(v*w(z)*iz(z,p) for z,v in mesh([0,7,31,127,511,1050],n))
    assert R0<1
    d=D(1060)
    for _ in range(14):
        e=R0+m.fsum(v*w(z)*iz(z,p) for z,v in mesh([1050,d],n))-1
        if abs(e)<D('1e-82'):return d
        d-=e/(w(d)*iz(d,p))
        assert d>1050
    raise ArithmeticError('drag')
def row(knots,n,p,q,kind):
    res=[D(0)]*len(x)
    for t,v in mesh(knots,n):
        a=t if kind=='r' else 1/(1+t)
        g=kernel(a)
        hp,hq=[m.sqrt(base(a)+m.fdot(g,b)) for b in (p,q)]
        factor=cs(a) if kind=='r' else (a if kind=='m' else a*a*(w(t) if kind=='d' else 1))
        coef=v*factor/(hp*hq*(hp+hq))
        for j,k in enumerate(g):res[j]+=coef*k
    return res
def step(p,q,n):
    dp,dq=drag(p,n),drag(q,n)
    num,den=D(0),D(0)
    for z,v in mesh([dp,dq],n):
        val=iz(z,q)
        num+=v*cs(1/(1+z))*val
        den+=v*w(z)*val
    A=num/den if dp!=dq else cs(1/(1+dp))/w(dp)
    drow=row([0,7,31,127,511,1050,dp],n,p,q,'d')
    srow=row([0,D('.00003'),D('.0001'),D('.0003'),1/(1+dp)],n,p,q,'r')
    rows=[row([l,r],n,p,q,kind) for l,r in zip(zlist,zlist[1:]) for kind in ('z','m')]
    rows.append([b+A*a for a,b in zip(drow,srow)])
    v=list(m.lu_solve(m.matrix([b[:-1] for b in rows]),m.matrix([-b[-1] for b in rows])))+[D(1)]
    assert all(a*b<0 for a,b in zip(v,v[1:]))
    c=2*(3*alpha-1-R)/m.fsum((3+y)*abs(b) for y,b in zip(x,v))
    pair=tuple(tuple(max(D(0),sign*c*b) for b in v) for sign in (1,-1))
    assert max(map(m.fsum,pair))<alpha
    return pair
def solve(n):
    p=q=(D('.1'),)*6
    for j in range(24):
        a,b=step(p,q,n)
        diff=max(abs(r-t) for r,t in zip(a+b,p+q))
        p,q=a,b
        if diff<D('1e-52'):return p,q,j+1,diff
    raise ArithmeticError('fixed point failed')
def probe(p):
    # Tanh-sinh with alternative variable for the drag integral.
    tau=lambda a:w(1/a-1)/m.sqrt(Q(a,p))
    depth=lambda z:m.quad(tau,[1/(1+z),1/D(1051),1/D(8),1])
    d=m.findroot(lambda z:depth(z)-1,(D(1051),D(1080)),tol=D('1e-67'))
    r=m.quad(lambda a:cs(a)/m.sqrt(Q(a,p)),[0,D('0.0001'),1/(1+d)])
    obs=[m.quad(lambda t:(1+t)**j*iz(t,p),[l,h]) for l,h in zip(zlist,zlist[1:]) for j in [0,1]]
    return obs+[r],d
if __name__=='__main__':
    print('Illustrative shells only. Precision',m.mp.dps)
    print('B, R, squared speed cap, z',*map(fmt,[B,R,s,*zlist]))
    p,q,it,err=solve(40)
    print('iterations and last weight change',it,fmt(err))
    print('squared speed, P weight, Q weight')
    for y,a,b in zip(x,p,q):print(fmt(y),m.nstr(a,76),m.nstr(b,76))
    print('vacuum',*[fmt(alpha-m.fsum(t)) for t in [p,q]])
    print('qP qQ',fmt(qi(p)),fmt(qi(q)))
    assert qi(p)*qi(q)<0 and abs(qi(p)+qi(q))<D('1e-74')
    print('Computing independent integrals')
    a,dp=probe(p)
    b,dq=probe(q)
    print('drag P, Q, difference',fmt(dp),fmt(dq),fmt(dp-dq))
    for name,u,v in zip(['chi1','relative1','chi2','relative2','sound'],a,b):
        print(name,fmt(u),fmt(v),fmt(u-v))
    assert max(abs(u-v) for u,v in zip(a,b))<D('1e-43')
    assert D('1e-13')<abs(dp-dq)<D('1e-11')
    print('PASS numerical checks only')
