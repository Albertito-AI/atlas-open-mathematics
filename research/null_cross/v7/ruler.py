"""Independent drag roots and sound horizons for Five Spheres VI, section 14.

Run python -B ruler.py with mpmath, NumPy and SciPy. Units c=H0=1.
The opacity is a prescribed illustration, not a recombination calculation.
Fractions below are the rounded present GAS ENERGY fractions printed in
maxwell_pair.txt of Five Spheres VI (doi:10.5281/zenodo.25703000), in
increasing scale order. P has the higher vacuum fraction and Q the lower.
These numerical diagnostics are not interval-certified.
"""
from functools import lru_cache
import mpmath as mp
import numpy as np
from scipy.special import kve, roots_legendre

mp.mp.dps = 85
D = mp.mpf
S, B, R = D('1e-14'), D('.05'), D('.00009')
RB = D(675)  # 3 Omega_b / (4 Omega_gamma), .045 baryons, .00005 photons
T = tuple(D(1+2*j)/12 for j in range(6))
TAU = tuple(t*S for t in T)
P = (
    D('0.0'),
    D('0.1926708333332769327920851958312498709063398818970492580688964969760706155394644679014266326263632790746194010556'),
    D('0.0'),
    D('0.3853416666667016980830543110906345446033661542268708035564812915648922375269317329646517855972555408238526769595'),
    D('0.0'),
    D('0.03853416666668495305819382625069290116523775214104814061931844680017006867520254906717327108879349047923043125438'),
)
Q = (
    D('0.03853416666664799493347284439439922145131675434892528451625327911695137810790111695166925265628601228094561836385'),
    D('0.0'),
    D('0.3853416666666277818336123473780471851759405151906346513648545084623157146746832349064228669959041524478998324435'),
    D('0.0'),
    D('0.192670833333387807166248141400130910047686518725408266363588447761866426995823793398972070088413789435415729411'),
    D('0.0'),
)
V = tuple(1-B-R-sum(p) for p in (P,Q))


def coeffs(n):
    c = [D(1)]
    for i in range(1,n+1):
        c.append(c[-1]*(D('1.5')-i)*(2*i+1)/i)
    return c


CO = coeffs(16)
J0 = [mp.polyval(CO[::-1],t) for t in TAU]
GAS = [[(tau,w/j) for tau,w,j in zip(TAU,p,J0) if w] for p in (P,Q)]


@lru_cache(None)
def rule(order):
    nodes, weights = mp.gauss_quadrature(order, 'legendre')
    return tuple(zip(nodes,weights))


def grid(cuts, order):
    for a,b in zip(cuts,cuts[1:]):
        for y,w in rule(order):
            yield (a+b+(b-a)*y)/2, (b-a)*w/2


def drag(i, order, degree):
    # x=1+z. Optically weighted 1/H dz in log x. Split at both jumps.
    # For J(b)=E sqrt(1+bW), W chi-square(3), the first omitted Taylor
    # term bounds the finite expansion error in magnitude for all b>=0.
    assert abs(CO[degree+1])*(max(TAU)*1200**2)**(degree+1)<D('1e-60')
    def integrand(y):
        x = mp.exp(y)
        gas = sum(m*mp.polyval(CO[degree::-1],tau*x*x) for tau,m in GAS[i])
        return D('.002')/RB*x*x/mp.sqrt(R+(B+gas)/x+V[i]/x**4)
    def part(a,b):
        return sum(w*integrand(y) for y,w in grid([a,b],order))
    y1, y2 = mp.log(8), mp.log(1051)
    base = part(0,y1)+D('.0002')*part(y1,y2)
    assert base<1<base+part(y2,mp.log(1200))
    y = mp.log(1080)
    for _ in range(10):
        residual = base+part(y2,y)-1
        if abs(residual)<D('1e-68'):
            return mp.exp(y)-1
        y -= residual/integrand(y)
        assert y2<y<mp.log(1200)
    raise ArithmeticError('drag solve did not settle')


def cuts(d):
    return [D(0)]+[D('1e-7')*2**i for i in range(-4,14)]+[1/(1+d)]


def sound(i,d,order):
    # Direct Maxwell integration in the radius p/sqrt(tau). The tail
    # beyond 16 is negligible at the displayed precision. Split the
    # a-integral on both sides of the relativistic transition.
    radial = [(r*r, mp.sqrt(2/mp.pi)*r*r*mp.exp(-r*r/2)*w)
              for r,w in grid([0,D('.04'),D('.2'),1,3,6,10,16],order)]
    gas = [(t*r2,m*w) for t,m in GAS[i] for r2,w in radial]
    total = D(0)
    for a,w in grid(cuts(d),order):
        a2 = a*a
        energy = R+B*a+V[i]*a2*a2+sum(m*mp.sqrt(a2+b) for b,m in gas)
        total += w/mp.sqrt(3*(1+RB*a)*energy)
    return total


def bessel(i,d):
    # Independent double-precision check. Substituting p=a sinh(v)
    # in the Maxwell integral gives a² exp(y) K_1(y)/sqrt(2 pi tau),
    # where y=a²/(4 tau). kve is the exponentially scaled Bessel K.
    x,w = roots_legendre(80)
    ans = 0.
    edges = list(map(float,cuts(d)))
    for l,h in zip(edges,edges[1:]):
        a = (l+h+(h-l)*x)/2
        energy = float(R)+float(B)*a+float(V[i])*a**4
        for t,m in GAS[i]:
            energy += float(m)*a*a*kve(1,a*a/(4*float(t)))/np.sqrt(2*np.pi*float(t))
        ans += (h-l)/2*np.dot(w,1/np.sqrt(3*(1+675*a)*energy))
    return ans


def main():
    print('VI Maxwell pair. P high vacuum, Q low vacuum. Units c=H0=1.')
    print('Fixed ionisation profile. Opacity changes at z=7 and 1050.')
    roots = []
    for order,degree in [(56,10),(72,14)]:
        d = tuple(drag(i,order,degree) for i in (0,1))
        roots.append(d)
        print('Drag order, degree', order, degree, 'd_P - d_Q',mp.nstr(d[0]-d[1],12))
    print('d_P',mp.nstr(d[0],55))
    print('d_Q',mp.nstr(d[1],55))
    print('Maximum root change',mp.nstr(max(abs(x-y) for x,y in zip(*roots)),5))
    assert max(abs(x-y) for x,y in zip(*roots))<D('1e-52')
    assert abs((roots[0][0]-roots[0][1])/(d[0]-d[1])-1)<D('1e-9')
    with mp.workdps(34):
        radii = []
        for order in (16,24):
            r = tuple(sound(i,d[i],order) for i in (0,1))
            radii.append(r)
            print('Radial and outer orders',order,'r_P - r_Q',mp.nstr(r[0]-r[1],14))
        print('r_P',mp.nstr(r[0],18))
        print('r_Q',mp.nstr(r[1],18))
        gap = r[0]-r[1]
        cross = tuple(bessel(i,d[i]) for i in (0,1))
        assert max(abs(x-y) for x,y in zip(*radii))<D('1e-18')
        assert max(abs(D(x)-y) for x,y in zip(cross,r))<D('1e-15')
        print('Scaled Bessel check agrees in both radii to absolute error below 1e-15.')
        moment = sum((p-q)*t*mp.log(t) for p,q,t in zip(P,Q,T))
        leading = 3*S*moment/(8*mp.sqrt(3)*R**D('1.5'))
        print('Signed t log t moment',mp.nstr(moment,14))
        print('Leading estimate',mp.nstr(leading,14))
        print('Gap / leading estimate',mp.nstr(gap/leading,14))
        print('Gap / r_Q',mp.nstr(gap/r[1],12))
        assert gap<0 and abs(gap/leading-1)<D('.01')
    print('PASS. Numerical diagnostics only.')


if __name__=='__main__':
    main()
