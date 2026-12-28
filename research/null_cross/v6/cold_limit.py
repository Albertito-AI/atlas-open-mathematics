#!/usr/bin/env python3
"""Reproduce the cold-limit constants and a centred five-distance pair.

Run python -B cold_limit.py. Requires mpmath only. Fractions are present
energy fractions. Calculations are high-precision diagnostics, not rigorous
interval enclosures. The variable u is (1+z)^2 - 1. The fixed point uses
Gauss-Legendre integration in u. The separate distance test uses tanh-sinh
integration in redshift with the original Hubble function.
"""
import mpmath as mp

mp.mp.dps = 125
R = mp.mpf
ZERO, ONE = R(0), R(1)
Z = tuple(map(R, ("0", ".1", ".3", ".6", "1", "1.5")))
U = tuple((1+z)**2-1 for z in Z)
N = len(Z)-1
S = R("1e-6")
X = tuple(S*(1-mp.cos(j*mp.pi/N))/2 for j in range(N+1))
assert min(X) == 0 and max(X) == S
HALF = ONE/2


def fmt(a, k=65):
    return mp.nstr(a, k)


def legendre_rule(order):
    """Newton iteration near each positive root. Even orders only."""
    assert order%2 == 0
    out = []
    for i in range(1,order//2+1):
        y = mp.cos(mp.pi*(i-R(".25"))/(order+HALF))
        for _ in range(12):
            a,b = ONE,y
            for j in range(2,order+1):
                a,b = b,((2*j-1)*y*b-(j-1)*a)/j
            deriv = order*(a-y*b)/(1-y*y)
            step = b/deriv
            if abs(step) < R("1e-122"):
                break
            y -= step
        else:
            raise ArithmeticError("Legendre refinement failed")
        w = 2/((1-y*y)*deriv**2)
        out.extend([(-y,w),(y,w)])
    assert abs(mp.fsum(w for _,w in out)-2) < R("1e-117")
    return sorted(out)


def make_bins(order):
    rule = legendre_rule(order)
    bins = []
    for lo,hi in zip(U,U[1:]):
        row = []
        for y,w in rule:
            u = (hi+lo+(hi-lo)*y)/2
            kernel = tuple(mp.sqrt(1+u*x) for x in X) + ((1+u)**(-3*HALF),)
            h = (hi-lo)*w*(1+u)**(-R("1.25"))/4
            row.append((u,h,kernel))
        bins.append(row)
    return bins


def limits(v, bins):
    """Weighted bin projection of 1-(1+u)^(-3/2), in ascending powers."""
    A = []
    for row in bins:
        a = [ZERO]*(N+1)
        for u,h,kernel in row:
            g = 1-kernel[-1]
            b = h/(2*(1-v*g)**(3*HALF))
            a = [p+b*f for p,f in zip(a, [u**k for k in range(1,N+1)]+[g])]
        A.append(a)
    p = mp.lu_solve(mp.matrix([a[:-1] for a in A]),mp.matrix([a[-1] for a in A]))
    cn = mp.binomial(HALF,N)
    C = (1-v)*mp.power(2,2-2*N)*abs(cn/p[N-1])
    Q = (3*HALF-p[0])*C
    assert cn*p[N-1] > 0 and Q > 0
    return p[0],p[N-1],C,Q


def q(model):
    return (1+mp.fdot(X,model[:-1])-3*model[-1])/2


def update(pair,bins):
    """Split the signed solution into gas measures, then add shared vacuum."""
    high, low = pair
    matrix = [[ONE]*(N+2)]
    for row in bins:
        a = [ZERO]*(N+2)
        total = ZERO
        for _,h,kernel in row:
            l = mp.sqrt(mp.fdot(low,kernel))
            r = mp.sqrt(mp.fdot(high,kernel))
            b = h/(l*r*(l+r))
            a = [t+b*k for t,k in zip(a,kernel)]
            total += b
        matrix.append([t/total for t in a])
    # Coefficient +1 for vacuum. The other columns must cancel it.
    w = mp.lu_solve(mp.matrix([a[:-1] for a in matrix]),
                    mp.matrix([-a[-1] for a in matrix]))
    signed = tuple(w)+(ONE,)
    pos = tuple(max(t,ZERO) for t in signed)
    neg = tuple(max(-t,ZERO) for t in signed)
    norm = mp.fsum(pos)
    raw = [tuple(t/norm for t in a) for a in (pos,neg)]
    mean = (q(raw[0])+q(raw[1]))/2
    shared = mean/(1+mean)
    assert 0 < shared < 1
    return tuple(tuple((1-shared)*t for t in a[:-1])+
                 (shared+(1-shared)*a[-1],) for a in raw)


def difference(a,b):
    return max(abs(p-q0) for p,q0 in zip(a[0]+a[1],b[0]+b[1]))


def solve(bins):
    model = (ONE/(N+1),)*(N+1)+(ZERO,)
    pair = (model,model)
    for j in range(1,31):
        newer = update(pair,bins)
        residual = difference(newer,pair)
        if residual < R("1e-83"):
            return pair,j,residual
        pair = newer
    raise ArithmeticError("Fixed point did not settle")


def distance(z,model):
    """Independent integration in z, separately for the two full models."""
    shells = [(x,m) for x,m in zip(X,model[:-1]) if m > 0]
    def inverse_rate(y):
        a_inv = 1+y
        gas = mp.fsum(m*mp.sqrt(1-x+x*a_inv**2) for x,m in shells)
        return 1/mp.sqrt(model[-1]+a_inv**3*gas)
    return mp.quad(inverse_rate,[ZERO,z],method="tanh-sinh")


def main():
    print("Dimensionless synthetic distances, common H0, no other components.")
    print("mpmath",mp.__version__,"decimal precision",mp.mp.dps)
    print("Redshifts",*[fmt(z) for z in Z[1:]],"cap s",fmt(S))
    print("C and Q multiply s^5 in the leading vacuum and q diameters.")
    coarse,fine = make_bins(72),make_bins(108)
    for v in [ZERO,ONE/3,R(".7")]:
        vals = limits(v,fine)
        check = limits(v,coarse)
        print("v",fmt(v))
        for name,num in zip(["p_1","p_5","C","Q"],vals):
            print(" ",name,fmt(num))
        assert max(abs(a-b) for a,b in zip(vals,check)) < R("1e-80")
    pair,j,res = solve(fine)
    other = solve(coarse)[0]
    change = difference(pair,other)
    assert change < R("1e-80")
    print("Symmetric fixed point at s=1e-6. Gauss orders 72 and 108.")
    print("Iterations including residual calculation",j)
    print("108-node map sup residual",fmt(res,8))
    print("Largest mass change across orders",fmt(change,8))
    high,low = pair
    for model in pair:
        assert min(model) >= 0 and abs(mp.fsum(model)-1) < R("1e-87")
    assert high[-1] > low[-1] and q(high)<0<q(low)
    assert abs(q(high)+q(low)) < R("1e-87")
    print("x | high vacuum | low vacuum (rounded for display only)")
    for x,m,n in zip(X, high[:-1],low[:-1]):
        print(fmt(x,76),fmt(m,76),fmt(n,76))
    print("V",fmt(high[-1],76),fmt(low[-1],76))
    print("q",fmt(q(high),55),fmt(q(low),55))
    C,Q = limits(ONE/3,fine)[2:]
    for name,gap,leading in [("V",high[-1]-low[-1],C),("q",q(low)-q(high),Q)]:
        print(name,"gap",fmt(gap,55),"ratio to leading",fmt(gap/(leading*S**N),24))
        assert abs(gap/(leading*S**N)-1) < R("1e-4")
    print("Independent tanh-sinh check, full working-precision masses.")
    print("z | D_high | D_high - D_low")
    with mp.workdps(135):
        for z in Z[1:]+(R("2"),):
            a,b = distance(z,high),distance(z,low)
            print(fmt(z),fmt(a,50),fmt(a-b,14))
            if z in Z:
                assert abs(a-b)<R("1e-85")
            else:
                assert abs(a-b)>R("1e-42")
    print("Checks passed. Numerical diagnostics, not interval certificates.")


if __name__ == "__main__":
    main()
