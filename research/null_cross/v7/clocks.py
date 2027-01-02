"""Test a growth limit and an exactly soluble angular transform.
The second test is a transfer-kernel example with prescribed sources.
Neither calculation generates the nonconstructive pair of Theorem 1.
"""
import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.special import roots_legendre,eval_legendre
# Coasting today. A dust and radiation background with no moving gas.
rad=0.00009
matter=(2-4*rad)/3
vac=1-matter-rad
def calH(a):return np.sqrt(rad/a**2+matter/a+vac*a**2)
def grav(a):return 1.5*matter/a+2*rad/a**2
def ode(a,D):return (1-grav(a)*D)/(a*calH(a)**2)
ai=1/1001
a=np.geomspace(ai,1,501)
y=solve_ivp(ode,(ai,1.),[0.],t_eval=a,method='DOP853',rtol=1e-12,atol=1e-14).y[0]
assert np.all(np.diff(y)>0) and np.all(y<1/grav(a))
# Integrating factor 1/H(a) from d ln H/d ln a = -grav/calH^2.
check=quad(lambda b:1/calH(b)**3,ai,1.,epsabs=1e-13,epsrel=1e-13)[0]
assert abs(check-y[-1])<2e-12
print('Long wavelength marker at a=1, differential and integral',round(y[-1],12),round(check,12))
print('Minimum sampled fractional distance below instantaneous equilibrium',round(min(1-y*grav(a)),9))
# A=0, C=1 on [0,b], k=1. T_l = j_l prime(b) at l >= 2.
mp.mp.dps=80
b=mp.mpf('1.7')
def j(l,x):return mp.sqrt(mp.pi/(2*x))*mp.besselj(l+mp.mpf('.5'),x)
def coef(l):return l*j(l,b)/b-j(l+1,b)
x,w=roots_legendre(170)
signal=-x*x*(1-np.exp(-1j*float(b)*x))/(1j*x)
for l in range(2,9):
    num=1j**l*np.dot(w,signal*eval_legendre(l,x))/2
    assert abs(num-float(coef(l)))<4e-14
print('Snapshot length 1.7, numerical Legendre projection degrees 2 to 8 checked')
print('degree, log10 absolute multipole, raw length, length after leading prefactor correction')
for l in (4,8,16,32,64,128,256,512,1024,2048):
    amp=abs(coef(l));p=mp.fac2(2*l+1)*amp
    raw=p**(mp.mpf(1)/l)
    correct=(p/l)**(mp.mpf(1)/(l-1))
    print(l,*(mp.nstr(v,11) for v in (mp.log10(amp),raw,correct)))
assert abs(raw-b)<mp.mpf('.007') and abs(correct-b)<mp.mpf('.00001')
print('PASS. Synthetic diagnostics only.')
