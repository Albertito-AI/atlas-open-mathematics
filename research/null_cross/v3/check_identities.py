"""Pointwise algebraic checks for Five Spheres 3.0, using SymPy.

These checks start with stated field or constraint equations.
They do not prove existence, positivity, gluing or prior art.
"""
from sympy import symbols, Rational, simplify, exp, log, diff, sqrt, N

def check(name, residual):
    residue = simplify(residual)
    if residue != 0:
        raise ValueError((name, residue))
    print("OK", name)


r, q, s, t, p, w, l, j, z = symbols("r q r_s r_t Phi_s Phi_t logq_s r_ss Z_s")
# s,t are derivatives of r in the following jet algebra, not coordinates.
rst = (q-s*t)/r
phist = -(s*w+t*p)/r
m = r*(1-s*t/q)/2
logqst = -4*m*q/r**3-2*p*w
check("mixed X equation",2*r*rst+2*s*t-2*q)
check("mixed Z equation",logqst+rst/r-s*t/r**2+q/r**2+2*p*w)
H0 = symbols("Phi")
check("transport of H",rst*H0+s*w+t*p+r*phist-(q-s*t)*H0/r)
X = r**2
Xs = 2*r*s
Xt = 2*r*t
Xss = 2*(s**2+r*j)
Zst = -q/X-2*p*w
check("axis constraint", (Xss-(l+s/r)*Xs)/2+X*p**2-r*(j-l*s+r*p**2))
check("transport of constraint",
      (2*q*(z-Xs/(2*X))-Zst*Xs-2*q*z)/2+Xt*p**2+2*X*p*phist)
ms = diff(m,r)*s+diff(m,s)*(l*s-r*p**2)+diff(m,t)*rst+diff(m,q)*q*l
check("mixed mass flux",ms-r*r*t*p*p/(2*q))

mass, V, F, Pi, DV, dm = symbols("m V F Pi V_r m_r")
D = 1-2*mass/r+V**2
dD = diff(D,r)+diff(D,mass)*dm+diff(D,V)*DV
k = DV+r*Pi*F
check("radial momentum",2*(k-DV)/r-2*Pi*F)
h = 2*(1-D-r*dD)/r**2+(k+2*V/r)**2-(k**2+2*(V/r)**2)
rhs = r*r*((Pi-V*F)**2+(1-2*mass/r)*F**2)/2
check("Hamiltonian constraint", (h-2*(Pi**2+D*F**2)).subs(dm,rhs))
d, B, U, J = symbols("d B Bstar Bp")
theta = (U-B)/((1+d)*J-B)
check("common first moment", (1-theta)*B+(1+d)*theta*J-U)
check("preserved reading", (1-theta)*(1+d)+(1+d)*theta-(1+d))
R = symbols("R")
check("dust comparison", 2*(R-1)**2-R**2+2-(R-2)**2)
k0 = Rational(19,62)
bound = 121/(10*sqrt(62))*exp(44/(62*(1-k0)**2))
assert N(bound,40) < Rational(68,10)
print("Reversal estimate at R=10",N(bound,15))
