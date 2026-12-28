#!/usr/bin/env python3
"""Two three-temperature Gaussian-momentum mixtures with common backgrounds.

Run python -B maxwell_pair.py (requires cold_limit.py and mpmath). Each gas
coefficient is a present ENERGY fraction, not a number fraction. For W ~ chi^2_3
let J(a)=E sqrt(1+aW). The normalised gas kernel at u=(1+z)^2-1 is
J((1+u)tau)/J(tau), with tau the per-coordinate variance of p/(mc).
The calculations illustrate a theorem. They are not interval-certified.
"""
import mpmath as mp
from cold_limit import legendre_rule, fmt

mp.mp.dps = 225
R = mp.mpf
ZERO, ONE, HALF = R(0), R(1), R(".5")
B, RAD, S = R(".05"), R(".00009"), R("1e-14")
ALPHA = 1-B-RAD
Z = tuple(map(R, ("0", ".1", ".3", ".6", "1", "1.5")))
U = tuple((1+z)**2-1 for z in Z)
TAU = tuple(S*(1+2*j)/12 for j in range(6))
Z_TEST = R(2)
A_MAX = max(TAU)*(1+Z_TEST)**2


def coefficients(m):
    # E W^k = (2k+1)!! .  This is a finite Taylor formula with remainder.
    a = [ONE]
    for k in range(1,m+1):
        a.append(a[-1]*(HALF-k+1)*(2*k+1)/k)
    return a


def normalisers(m):
    a = coefficients(m)
    # E tau W / sqrt(1+tau W) = 2 tau J'(tau)
    J = lambda y: mp.polyval(a[::-1],y)
    J0 = tuple(J(t) for t in TAU)
    d = [2*k*c for k,c in enumerate(a)]
    first = tuple(mp.polyval(d[::-1],t)/j for t,j in zip(TAU,J0))
    return J,J0,first


def analytic_bound(m):
    # For w>=0, the magnitude of the Taylor derivative of order m+1
    # of sqrt(1+w) is largest at 0. Expectation preserves this bound.
    # The same argument applies to the derivative of order m of its
    # first derivative. No infinite power series is interchanged.
    rem = abs(coefficients(m+1)[-1])*A_MAX**(m+1)
    assert rem < R("1e-100") and 1+3*A_MAX < 2
    # J>=1 and J<=1+3a/2. The Taylor denominator exceeds 1-rem.
    # For ratios use |N_t/D_t-N/D| <= (r_N + |N/D| r_D)/(1-r_D).
    return rem, 3*rem/(1-rem), (2*(m+1)+1)*rem/(1-rem)


def prepare(order,m):
    J,J0,first = normalisers(m)
    rule = legendre_rule(order)
    rows = []
    for lo,hi in zip(U,U[1:]):
        row = []
        for y,w in rule:
            u = lo+(hi-lo)*(1+y)/2
            r = mp.sqrt(1+u)
            kernels = tuple(J((1+u)*t)/j for t,j in zip(TAU,J0))+(r**(-3),)
            h = w*(hi-lo)*(1+u)**(-R("1.25"))/4
            row.append((h,B+RAD*r,kernels))
        rows.append(row)
    return rows,first


def q(model,first):
    return (ONE+RAD+mp.fdot(first,model[:-1])-3*model[-1])/2


def update(pair,rows,first):
    # Present row, then one weighted integral for each increment.
    table = [[ONE]*7]
    for row in rows:
        a = [ZERO]*7
        total = ZERO
        for h,known,f in row:
            r,l = [mp.sqrt(known+mp.fdot(model,f)) for model in pair]
            b = h/(r*l*(r+l))
            total += b
            a = [x+b*y for x,y in zip(a,f)]
        table.append([x/total for x in a])
    signed = tuple(mp.lu_solve(mp.matrix([a[:-1] for a in table]),
                               mp.matrix([-a[-1] for a in table])))+(ONE,)
    assert all(signed[j]*signed[j+1]<0 for j in range(5))
    scale = mp.fsum(t for t in signed if t>0)
    raw = [tuple(max(ZERO,s*t)/scale for t in signed) for s in (1,-1)]
    # Pairs have unknown-component budget ALPHA. A common vacuum v
    # centres the two q's. Mixing takes place inside the update.
    T = mp.fsum(mp.fdot(first,p[:-1])-3*p[-1] for p in raw)/2
    v = (ONE+RAD+ALPHA*T)/(3+T)
    assert 0<v<ALPHA
    return tuple(tuple((ALPHA-v)*t for t in p[:-1])+
                 (v+(ALPHA-v)*p[-1],) for p in raw)


def gap(a,b):
    return max(abs(x-y) for x,y in zip(a[0]+a[1],b[0]+b[1]))


def solve(order,m):
    rows,first = prepare(order,m)
    initial = (ALPHA/6,)*6+(ZERO,)
    pair = (initial,initial)
    for it in range(1,31):
        new = update(pair,rows,first)
        change = gap(pair,new)
        if change < R("1e-122"):
            return pair,first,it,change
        pair = new
    raise ArithmeticError("Iteration did not settle")


def exact_J(a,power=HALF):
    # Tricomi's integral after t=aW: E(1+aW)^power = x^b U(b,b+1+power,x).
    x,b = 1/(2*a),3*HALF
    return x**b*mp.hyperu(b,b+1+power,x)


def check_momentum(first):
    # Direct expectation over the standard Maxwell radius at the worst a.
    direct = mp.sqrt(2/mp.pi)*mp.quad(
        lambda r: r*r*mp.exp(-r*r/2)*mp.sqrt(1+A_MAX*r*r),
        [0,1,4,10,25,mp.inf])
    jerr = abs(direct-exact_J(A_MAX))
    print("Direct Maxwell integral versus Tricomi U at largest a",fmt(jerr,9))
    assert jerr < R("1e-145")
    norms = tuple(exact_J(t) for t in TAU)
    first_u = tuple(1-exact_J(t,-HALF)/j for t,j in zip(TAU,norms))
    ferr = max(abs(x-y) for x,y in zip(first,first_u))
    print("Largest first-moment difference from Tricomi U",fmt(ferr,9))
    assert ferr < R("1e-145")
    return norms,first_u


def check_distances(pair,norms):
    # Direct redshift integration, Tricomi U kernels, no Taylor polynomial.
    # Evaluate a difference of inverse Hubble functions, not the weighted
    # moment system used to determine the masses.
    def integrand(z):
        y = 1+z
        kernels = tuple(exact_J(y*y*t)/j for t,j in zip(TAU,norms))
        def inv(model):
            matter = B+mp.fdot(model[:-1],kernels)
            return ONE/mp.sqrt(y**3*(matter+y*RAD)+model[-1])
        return inv(pair[0])-inv(pair[1])
    print("Direct tanh-sinh redshift integration with Tricomi U, full internal masses")
    print("z | D_high - D_low")
    # Integrating cumulative differences directly also covers the held-out z.
    for z in Z[1:]+(Z_TEST,):
        value = mp.quad(integrand,[0,z],method="tanh-sinh")
        print(fmt(z),fmt(value,16))
        if z in Z:
            assert abs(value)<R("1e-139")
        else:
            assert abs(value)>R("1e-78")


def main():
    print("Synthetic three-scale Maxwell pair per model. Common H0.")
    print("mpmath",mp.__version__,"decimal precision",mp.mp.dps)
    print("s, B, R, alpha",*[fmt(t) for t in (S,B,RAD,ALPHA)])
    print("tau_j = (1+2j)s/12; variance in each momentum coordinate, not a speed cap.")
    print("a_max",fmt(A_MAX),"includes the test at z=2.")
    for m in (17,23):
        print("Degree",m,"uniform analytic bounds on J, kernel, first moment (before rounding)")
        print(*[fmt(v,12) for v in analytic_bound(m)])
    pair,first,it,change = solve(152,23)
    other,_,_,_ = solve(108,17)
    high,low = pair
    print("Gauss orders 152/108, Taylor degrees 23/17")
    print("Iterations including residual evaluation",it,"map residual",fmt(change,8))
    print("Maximal change across orders and degrees",fmt(gap(pair,other),9))
    assert gap(pair,other) < R("1e-116")
    for p in pair:
        assert min(p)>=0 and abs(mp.fsum(p)-ALPHA)<R("1e-140")
        assert sum(x>0 for x in p[:-1])==3
    assert all(x*y==0 for x,y in zip(high[:-1],low[:-1]))
    assert high[-1]>low[-1] and q(high,first)<0<q(low,first)
    assert abs(q(high,first)+q(low,first)) < R("1e-145")
    print("j | high-vacuum gas fraction | low-vacuum gas fraction (rounded only for display)")
    for j,(x,y) in enumerate(zip(high[:-1],low[:-1])):
        print(j,fmt(x,112),fmt(y,112))
    print("Vacuum",fmt(high[-1],112),fmt(low[-1],112))
    print("Vacuum gap",fmt(high[-1]-low[-1],63))
    print("q high, q low",fmt(q(high,first),63),fmt(q(low,first),63))
    print("q gap",fmt(q(low,first)-q(high,first),63))
    # Intentional failure test: rounding gas masses and recomputing the
    # vacuum by normalisation does not preserve the tiny acceleration split.
    def quantised(p):
        gas = tuple(R(fmt(t,20)) for t in p[:-1])
        return gas+(ALPHA-mp.fsum(gas),)
    rounded_q = [q(quantised(p),first) for p in pair]
    print("q after rounding gas weights to 20 significant digits and recomputing V",
          *[fmt(t,10) for t in rounded_q])
    assert max(abs(t) for t in rounded_q)>R("1e-60")
    with mp.workdps(168):
        norms,first_u = check_momentum(first)
        assert max(abs(q(p,first_u)-q(p,first)) for p in pair)<R("1e-145")
        check_distances(pair,norms)
    print("All checks passed. Numerical diagnostics only, no certified numerical root.")


if __name__=="__main__":
    main()
