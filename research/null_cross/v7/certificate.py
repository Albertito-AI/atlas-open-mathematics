"""Rational arithmetic for the sign certificate and symbolic tests of transport.
This checks inequalities in the proof, not a numerical fixed point.
"""
from fractions import Fraction as F
from math import prod, factorial
import sympy as sy
s=F(1,10**14)
U=F(21,4)
t=[F(11,10),F(13,10),F(8,5),F(2),F(5,2)]
v=[F(2*j+1,12) for j in range(6)]
poly=lambda a:prod(a-F(j,6) for j in range(1,6))
def c(j):return abs(prod(F(1,2)-l for l in range(j)))/factorial(j)
def h(j):return prod(F(3,2)+l for l in range(j))/factorial(j)
def d(j):return prod(2*l+1 for l in range(1,j+1))
ratios=[h(j)/(c(j)*d(j)) for j in range(1,6)]
assert ratios==[1,1,F(1,3),F(1,15),F(1,105)]
assert max((j-F(1,2))*(1+U)*(2*j+3)+F(3,2) for j in range(1,6))<400
assert all(poly(a)*poly(b)<0 for a,b in zip(v,v[1:]))
lower=min(abs(poly(a)) for a in v)
upper=F(1,10500)+8*401*s
assert abs(poly(-1))<8 and lower==F(45,12**5)>F(18,10**5)>F(96,10**6)>upper
print('Separating polynomial, minimum and putative upper bound',lower,upper)
err=100*c(6)*d(6)*s
assert err<F('2.78e-9')
assert (h(6)+err)*U**6<65000
g5=1/(t[-1]*prod(z*z for z in t))
g4=2*h(4)/(10200-U)
assert g5>F('.003') and g4<F('.0005')
g6=(g5-g4)/19599
assert g6>F('1.25e-7')
tail=(F('1.25e-7')-err)*(10200-U)**6
assert tail>10**17
print('Gas sixth divided difference bound',err)
print('Low-redshift and tail bounds',float((h(6)+err)*U**6),float(tail))
op=F('.002')/675
assert op*F('.0002')*101**3>F('.0006')
lo=op*F('1.5')*F('2.5')**6*65000/2
hi=F('.0006')*39*10**17/(2*140**3)
assert lo<40 and hi>10**8
assert op*F(9,2)*F(2,5)*(8**2*3+F('.0002')*1051**2*33)<F('.04')
print('Depth contributions, upper and lower',float(lo),float(hi))
x,t=sy.symbols('x t',positive=True)
E=sy.sqrt(1+(t*t-1)*x)
beta=t*sy.sqrt(x)/E
D=lambda p:2*x*(1-x)*sy.diff(p,x)
for j in range(3):
    power=E*beta**j
    assert sy.simplify((3+x)+D(power)/power-(3+j+(1-j)*beta**2))==0
assert sy.simplify(D(beta)-beta*(1-beta**2))==0
assert sy.simplify(sy.diff(1/E,t)+t*x/E**3)==0
print('PASS exact inequalities and symbolic energy, momentum, stress, label and phase identities')
