"""Two extra fixed points for the five target redshifts in Five Spheres V.
A base pair is built from the current common weight. Changing its shared
component INSIDE the map is necessary for the final distance identities.
"""
from decimal import Decimal as D, localcontext
from distance_pair import Z, nodes, bins, step, gap, dot, chi, ONE, ZERO


def decel(x, model):
    return (ONE + dot(x,model[:-1]) - 3*model[-1])/2


def centred(base,x,mode):
    if mode=='opposite':
        a=D('0.25')
        average=sum(decel(x,m) for m in base)/2
        q_common=-a*average/(ONE-a)
        vacuum=(ONE-2*q_common)/3
    elif mode=='accelerating':
        a=D('0.30')
        vacuum=ONE
    else:
        raise ValueError(mode)
    assert ZERO<=vacuum<=ONE
    common=(ONE-vacuum,)+(ZERO,)*(len(x)-1)+(vacuum,)
    return tuple(tuple(a*t+(ONE-a)*u for t,u in zip(m,common)) for m in base)


def solve_pair(x,mode,order):
    data=bins(x,order)
    pair=((ONE/len(x),)*len(x)+(ZERO,),)*2
    for it in range(1,50):
        base=step(pair,data)[0]
        new=centred(base,x,mode)
        residual=gap(new,pair)
        pair=new
        if residual<D('1e-46'):
            return pair,it,residual
    raise RuntimeError('Iteration did not settle. Existence alone does not imply convergence.')


def main():
    with localcontext() as c:
        c.prec=68
        x=nodes()
        for mode in ['opposite','accelerating']:
            print('Experiment:',mode)
            pair,it,res=solve_pair(x,mode,56)
            other=solve_pair(x,mode,84)[0]
            print('Iteration count',it,'last change',f'{res:.3E}')
            print('Largest change going from order 56 to order 84',f'{gap(pair,other):.3E}')
            assert gap(pair,other)<D('1e-39')
            assert all(min(m)>=0 and abs(sum(m)-1)<D('1e-60') for m in pair)
            qp, qm=[decel(x,m) for m in pair]
            print('High vacuum, low vacuum',*[f'{m[-1]:.22f}' for m in pair])
            print('Vacuum gap',f'{pair[0][-1]-pair[1][-1]:.22f}')
            print('Deceleration high, low',f'{qp:+.20E}',f'{qm:+.20E}')
            assert qp<qm
            if mode=='opposite':
                assert qp<0<qm and abs(qp+qm)<D('1e-60')
            else:
                assert qm<0 and pair[1][-1]==D('.70')
            print('x   high vacuum world   low vacuum world')
            for xx,p,m in zip(x,*pair):
                print(f'{xx:.19f}    {p:.22f}    {m:.22f}')
            # Independent integration of the distance differences in t.
            for row in bins(x,84):
                diff=sum(h*(1/dot(pair[0],f).sqrt()-1/dot(pair[1],f).sqrt()) for h,f in row)
                assert abs(diff)<D('1e-42')
            print('All five order-84 distance increment residuals below 1e-42.')
            X=tuple(map(float,x))
            high,low=[tuple(map(float,m)) for m in pair]
            for z in list(map(float,Z[1:]))+[2.0]:
                d1,err1=chi(z,X,high)
                d2,err2=chi(z,X,low)
                print(f'z={z:.2f}  D_high-D_low={d1-d2:+.5E}  estimated error sum={err1+err2:.2E}')
                if z<2:
                    assert abs(d1-d2)<1e-13
            print()
        print('Computational checks of synthetic models. No rigorous numerical enclosures.')


if __name__=='__main__':
    main()
