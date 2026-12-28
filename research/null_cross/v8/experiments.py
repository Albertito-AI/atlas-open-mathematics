"""Dimensionless checks from Five Spheres VIII and the identity paper."""
from math import sqrt, prod
import mpmath as mp
import numpy as np
from scipy.special import spherical_jn
from scipy.integrate import quad
from scipy.optimize import brentq
import sympy as s

def angular(l,Y=6):
    # W=1. Multiply by (2l+1)!! analytically before taking the root.
    term=mp.mpf(1)
    total=term/(l*(l+1))
    for j in range(1,100):
        term*=-mp.mpf(Y)**2/(2*j*(2*l+2*j+1))
        total+=term/((l+2*j)*(l+2*j+1))
        if abs(term)<mp.mpf("1e-48"):break
    df=prod(range(1,2*l+2,2))
    return tuple(map(float,[mp.log10(abs(total)*mp.mpf(Y)**l/df),Y*abs(total)**(mp.mpf(1)/l),
                               Y*abs(total*l*(l+1))**(mp.mpf(1)/l)]))

def radius(n,e):
    # Unit ell-2 ball. First n coordinates, bounded absolute noise.
    b=np.sqrt(3.)*2.**(-np.arange(1,n+1,dtype=float))
    tail=2.**(-n)
    def norm2(c):
        return float(np.sum(np.minimum(c*b,e)**2)+(c*tail)**2)
    c=brentq(lambda u:norm2(u)-1,0,1.01/tail)
    v=np.minimum(c*b,e)
    assert abs(norm2(c)-1)<1e-10
    return float(b@v+c*tail**2)

def symbolic():
    # Projector and characteristic coefficients, growth, chemical denominator.
    b,t,z,a,d,H,J,X,M,p,q,r,u,v,w,m,k=s.symbols("b t z a d H J X M p q r u v w m k",positive=True)
    mat=s.Matrix([s.Rational(1,10),s.Rational(1,2),s.Rational(1,10)])*s.ones(1,3)
    assert mat**2==s.Rational(7,10)*mat
    assert s.simplify((6+s.Rational(8,5)*b)*5/(15+4*b)-2)==0
    assert s.simplify(s.diff((H+p)/(H*(H+q)),H)+(H**2+2*p*H+p*q)/(H*(H+q))**2)==0
    Dh=1/(a**3*H**2)+d*u/H
    assert s.simplify(2*H*u/d**2-2*H**2*Dh/d**3+2/(a**3*d**3))==0
    # Direct differentiation of the projective potential.
    f=(u+b*v)**2+q*v**2
    dr=lambda g:s.diff(g,u)*(-p*v)+s.diff(g,v)*u
    assert s.simplify(dr(dr(dr(f)))+4*p*dr(f))==0
    x,y=s.symbols("x y",positive=True)
    phase=s.sqrt(x/(a*a+(1-a*a)*x))
    assert s.simplify(2*x*(1-x)*s.diff(phase,x)-phase*(1-phase**2))==0
    assert s.simplify(1-5/(15+4*b)-2*b/(15+4*b)-(10+2*b)/(15+4*b))==0
    # Power-law obstruction: y=(1+z)^e
    assert s.simplify(((y-1)/b)/(1+b*((y-1)/b))-(1-1/y)/b)==0
    print('PASS symbolic projector, metric, chemistry, growth, curvature, streaming, Weyl, projective identities')

def growth(a,D=.3,R=.00009):
    J=lambda v:np.sqrt(R+D*v+(1-D-R)*v**4)
    H=J(a)/a**2
    g=H*quad(lambda u:u**3/J(u)**3,0,a,epsabs=1e-13,epsrel=1e-13)[0]
    return g

if __name__=="__main__":
    mp.mp.dps=58
    symbolic()
    print("order, log10 absolute potential transfer, raw, corrected length product")
    for l in (2,4,8,16,32,64,128,256,512):
        log,raw,corr=angular(l)
        print(l,*(round(a,9) for a in (log,raw,corr)))
        if l<=32:
            ref=quad(lambda u:(1/u-1)*spherical_jn(l,6*u),0,1,epsabs=1e-70,epsrel=1e-12)[0]
            assert abs(log-np.log10(abs(ref)))<1.e-10
    print("n, exact radius, radii at 0.001 and 0.02")
    for n in (0,1,2,5,10,15,20):
        assert abs(radius(n,0)-2.**(-n))<1e-11
        print(n,*('%.12g'%radius(n,e) for e in [0,.001,.02]))
    y=growth(1)
    print('growth today',y,'expected q0',(.9+4*.00009-2)/2)
    for h in [.1,.01,.001,1.e-4,1.e-5,1.e-6]:
        est=(1-(y-growth(1-h))/h)/y-1
        print(h,'backward estimate',est)
    assert abs(est+.54982)<1.e-5
    print("PASS. Illustrations and partial algebra checks only.")
