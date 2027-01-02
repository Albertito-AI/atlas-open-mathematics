"""Independent cold/measurement and boundary checks. Run python -B tests.py."""
from fractions import Fraction as R
from math import prod,comb,factorial,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import sky
def tests():
    us=[(1+R(z))**2-1 for z in [".1",".3",".6","1","1.5"]]
    for s,d in [(R('1e-6'),1),(R('1e-14'),10395)]:
        V=R(5,2)**13*s**5*d/99
        q=prod(us)*(R(3003,1024)*V+R(21,1024)*s**6*d*(13 if d>1 else 1))
        print("uniform bounds",float(V),float(q))
    I=lambda f,a,b:quad(f,a,b,epsabs=2.e-14,epsrel=2.e-14)[0]
    Z=[0,.1,.3,.6,1,1.5]
    D=lambda V,z:I(lambda x:(1+(1-V)*((1+x)**3-1))**(-.5),0,z)
    print("absolute epsilon, dust V width, dust opposite-sign |q|")
    for eps in (1e-6,1e-4,.001,.01):
        gap=brentq(lambda d: D(d,1.5)-D(0,1.5)-2*eps,0,1)
        amp=brentq(lambda t:D((1+2*t)/3,1.5)-D((1-2*t)/3,1.5)-2*eps,0,.5)
        print(eps,'%.11g'%gap,'%.11g'%amp)
        assert max(D(gap,z)-D(0,z) for z in Z)<=2*eps+1e-12
    U=np.array([0]+list(map(float,us)))
    g=lambda u:1-(1+u)**(-1.5)
    b=lambda u:(1+u)**(-1.25)/(4*(1-g(u)/3)**1.5)
    A=np.array([[I(lambda t:b(t)*t**k,a,h) for k in range(1,6)] for a,h in zip(U,U[1:])])
    p=np.linalg.solve(A,[I(lambda t:b(t)*g(t),a,h) for a,h in zip(U,U[1:])])
    B=np.linalg.solve(A,np.eye(5)-np.eye(5,k=-1))
    beta=1.5-p[0]
    print("p and beta at a coasting instant",p,beta)
    print("absolute distance box coefficients for Delta V and Delta q")
    for row in (-B[-1]/p[-1], B[0]+beta*B[-1]/p[-1]):
        print(2*sum(abs(row)))
    assert abs(p[4]-.02826329673310625)<1e-10
    print("Maxwell lower certificate at s=1e-14")
    c=sky.witness("-.636995058",shell="0")
    Umax=max(sky.Z)
    delta=3*R("1e-14")*(1+Umax)**3*((1+Umax)**2-1)/2
    bound=sky.root(sky.CUT_HI)+delta/2*(sky.root(sum(m*m/v for m,v in zip(sky.M,sky.V)))+sky.root(sky.CUT_HI))
    assert sky.root(c).lo>bound.hi
    print("certified norm comparison",float(sky.root(c)),float(bound))
    # b=t^2*(1-t)^5. Test both nontrivial stationary points of b''.
    for t in [0,1,(3-sqrt(2))/7,(3+sqrt(2))/7]:
        db2=2*(1-t)**3*(1-12*t+21*t*t)
        print("b'' extremum",t,db2)
        assert -.60<db2<=2
    print("PASS")
if __name__=="__main__": tests()
