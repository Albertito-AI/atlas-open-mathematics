"""Reproducibility checks for Five Spheres 5.1. No network or external data.
Use python -B adversarial_checks.py. These are diagnostics, not enclosures.
"""
from mpmath import mp
import sympy as sp
mp.dps=68
one=mp.mpf(1)
s=mp.mpf('.75')

def known_component():
    # Flat background, one matched distance to z=0.1.
    A=lambda z:(1+z)**3
    B=lambda z:A(z)*mp.sqrt(1+s*z*(z+2))
    L=lambda z,p:1+(1-p)*(A(z)-1)
    U=lambda z,q:1+(1-q)*(B(z)-1)
    D=lambda g:mp.quad(lambda z:1/mp.sqrt(g(z)),[0,mp.mpf('.1')])
    def optimum(p):
        target=D(lambda z:L(z,p))
        return mp.findroot(lambda q:D(lambda z:U(z,q))-target,(p,(p+1)/2))
    v=optimum(0)
    actual=lambda q:D(lambda z:(A(z)+U(z,2*q))/2)-D(A)
    assert B(mp.mpf('.1'))-1 < mp.mpf('.432')
    assert actual(v/2)<0<actual(one/2)
    vv=mp.findroot(actual,(v/2,one/4))
    assert vv>v/2 and abs(actual(vv))<mp.mpf('1e-60')
    # A generalised base fraction beta enters IN the distance integrand.
    print('s=3/4, one redshift 1/10, known dust fraction 1/2')
    for label,u in [('full width',v),('naive half',v/2),('attained gap',vv),
                    ('excess',vv-v/2),('naive high minus low D',actual(v/2))]:
        print(label,mp.nstr(u,26))

def crossing():
    # Independent check using derivatives of matter mass and density.
    b,L=sp.symbols('b Lambda',real=True)
    m=(sp.Rational(3,4)+b**2-L/3)/2
    W=sp.Rational(1,2)
    q=sp.Rational(1,4)
    Ht=-q+2*m+L/3-b**2
    EHt=q*W+2*q*W-6*m*W # E H = E(rho R) = 0
    assert sp.simplify(Ht-W)==0
    assert sp.simplify(-2*EHt-(sp.Rational(3,2)+3*b**2-L))==0
    print('PASS expanding-clock density and mass cross-check')

def noise():
    # Scalar design: derivative sign on either side of the proposed optimum.
    for ss in (mp.mpf('.05'),s,mp.mpf('.98')):
        for eps in (mp.mpf('1e-18'),mp.mpf('.001'),mp.mpf('.12')):
            q=1-2*eps
            V=lambda y:(ss/(y*y+ss-1))**mp.mpf('1.5')
            F=lambda y:(y-q)/(y-V(y))
            G=lambda y:q-V(y)+(y-q)*mp.diff(V,y)
            a=one
            c=one*2
            while G(c)<0:c*=2
            for _ in range(160):
                y=(a+c)/2
                if G(y)<0:a=y
                else:c=y
            u=(y*y-1)/ss
            assert F(y)<1 and mp.diff(F,y-(y-1)/100)<0<mp.diff(F,y+(y-1)/100)
            if eps<mp.mpf('1e-12'):
                assert abs(u/(4*mp.sqrt((ss+3)*eps/(3*ss*(5-ss))))-1)<mp.mpf('1e-6')
    print('PASS nine noise optima, including three small-error scale checks')

def coordinates():
    # n=3, five supports. Match distances, increasing q_now AND V.
    # Use direct z-space integration with a high-order Gauss rule and
    # independent adaptive recomputation. V compensates each gas change.
    x=[s*i/4 for i in range(5)]
    vs=(1+s/2)/(3+s/2)
    base=[(1-vs)/5]*5
    red=[mp.mpf(z) for z in ('0','.1','.6','1.5')]
    def R(z):
        return [(1+z)**3*mp.sqrt(1+w*z*(2+z))-1 for w in x]
    def h2(z,m):
        return 1+mp.fdot(m,R(z))
    def dec(m):
        return (1+mp.fdot(x,m)-3*(1-sum(m)))/2
    def check(m):
        return [mp.quad(lambda z: 1/mp.sqrt(h2(z,m)),[0,z1]) for z1 in red[1:]]
    assert abs(dec(base))<mp.mpf('1e-60')
    J=mp.matrix([[-mp.quad(lambda z:R(z)[j]/(2*h2(z,base)**mp.mpf('1.5')),[0,z1])
                     for j in range(5)] for z1 in red[1:]]+[[-1]*5,[(w+3)/2 for w in x]])
    assert abs(mp.det(J))>mp.mpf('1e-18')
    u,w=mp.gauss_quadrature(64,'legendre')
    bins=[[(z1*ww/2,R(z1*(1+uu)/2)) for uu,ww in zip(u,w)] for z1 in red[1:]]
    def distances(m):
        return [mp.fsum(ww/mp.sqrt(1+mp.fdot(rr,m)) for ww,rr in row) for row in bins]
    D=distances(base)
    d=mp.mpf('1e-9')
    def fun(*m):
        return tuple(a-c for a,c in zip(distances(m),D))+(one-sum(m)-vs-d,dec(m)-d)
    m=list(mp.findroot(fun,tuple(base),tol=mp.mpf('1e-55')))
    mismatch=max(abs(a-b) for a,b in zip(check(m),check(base)))
    assert min(m)>0 and min(1-sum(m)-vs,dec(m))>0 and mismatch<mp.mpf('1e-50')
    print('3 distances, 5 shells, V and q_now both increase by 1e-9')
    print('Jacobian determinant',mp.nstr(mp.det(J),20))
    print('max adaptive distance residual',mp.nstr(mismatch,6))
    print('minimum perturbed gas weight',mp.nstr(min(m),18))
    print('new gas masses',', '.join(mp.nstr(v,34) for v in m))

if __name__=='__main__':
    known_component()
    crossing()
    noise()
    coordinates()
