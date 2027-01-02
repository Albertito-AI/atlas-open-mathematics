"""Two independent integrations of the pure hydrogen model in Five Spheres VIII.
Parameters are model inputs in SI, not a fit to a sky. No helium or reionisation.
"""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from scipy.constants import c, G, h, k, m_e, m_p, electron_volt, sigma, parsec, physical_constants

H0=70e3/(1e6*parsec)
T0=2.7255
mu=m_e*m_p/(m_e+m_p)
th=physical_constants['Thomson cross section'][0]
ar=4*sigma/c
rho=3*H0**2/(8*np.pi*G)
Ob=.049
Og=ar*T0**4/(rho*c*c)
n0=Ob*rho/m_p
kap=c*th*n0/H0
L=3*Ob/(4*Og)
R=.00009
start=3001.
Lam=8.22458
E1=13.598*electron_volt/k
E2=E1/4
lya=h*c/(k*(E1-E2))
def alpha(T):
    u=T/1e4
    return 4.309e-19*u**(-.6166)/(1+.6703*u**.5300)
def phase(T):return (2*np.pi*mu*k*T/h**2)**1.5
def logH(t,dust):return .5*np.log(R*t**4+dust*t**3+1-R-dust)
def constants(t,M):
    Tr=T0*t
    n=n0*t**3
    b=alpha(Tr)*phase(Tr)*np.exp(-E2/Tr)
    p=b*np.exp(-(E1-E2)/Tr)
    return n*alpha(M),p,lya**3*n/(8*np.pi),b
def rhs(t,x,M,hp):
    rec,p,r,b=constants(t,M)
    A=r*Lam*(1-x)
    B=A+r*b*(1-x)
    gamma=8*th*ar*(T0*t)**4*x/(3*m_e*c*(1+x))
    return (rec*x*x-p*(1-x))*(hp+A)/(hp*(hp+B)), 2*M+gamma*(M-T0*t)/hp
def initial():
    m=T0*start
    r,p,*_=constants(start,m)
    return 2/(1+np.sqrt(1+4*r/p)),m
def run(dust,method="Radau",rtol=2e-9):
    def func(u,y):
        t=start*np.exp(-u)
        return -np.array(rhs(t,*y,H0*np.exp(logH(t,dust))))
    sol=solve_ivp(func,(0,np.log(start)),initial(),method=method,rtol=rtol,
        atol=[rtol*1.e-5,rtol*.001],dense_output=True,max_step=.026)
    assert sol.success,sol.message
    def curves(t):return sol.sol(np.log(start/t))
    def depth(t):return (kap/L)*t**3*curves(t)[0]*np.exp(-logH(t,dust))
    def cum(t):return quad(depth,1,t,epsabs=4e-10,epsrel=4e-10,points=[v for v in (20,500,850,1000) if v<t],limit=250)[0]
    td=brentq(lambda t:cum(t)-1,100,1800,xtol=1.e-9)
    r=quad(lambda a:1/np.sqrt(3*(1+L*a)*(R+dust*a+(1-R-dust)*a**4)),0,1/td,epsabs=1e-14)[0]
    return curves,np.array([td-1,r,r*c/H0/parsec/1e6,curves(1)[0],curves(1)[1],curves(1101)[0]])
if __name__=='__main__':
    print("Pure-H controls only. SI. H0 n0 Og L kap",H0,n0,Og,L,kap)
    print('X*, T*',*initial())
    bound=phase(T0*2000)*np.exp(-E1/(T0*2000))/(n0*start**3)*alpha(T0*start)/alpha(T0*2000**2/start)
    print('Barrier ratio and depth lower bounds',bound,.9*kap*(start**2-2000**2)/(2*L))
    assert bound>8.1 and .9*kap*(start**2-2000**2)/(2*L)>1
    for d in [.3,(2-4*R)/3]:
        u,a=run(d)
        v,b=run(d,'BDF',1.e-10)
        print('dust, q0',d,(3*d+4*R-2)/2)
        print("d, H0*r/c, Mpc, X(0), M(0), X(1100)")
        for res in (a,b):print(' '.join('%.11g'%x for x in res))
        table=np.linspace(1,start,4000)
        assert np.min(np.diff(u(table)[0]))>-1e-8 and np.allclose(a,b,rtol=8e-7,atol=2.e-10)
        print('maximum sampled X difference',np.max(np.abs(u(table)[0]-v(table)[0])))
    print('PASS numerical cross-check, no empirical inference')
