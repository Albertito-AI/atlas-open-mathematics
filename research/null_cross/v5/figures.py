"""Build the eight figures from the equations in Five Spheres V."""
from decimal import localcontext
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import brentq
from numpy.polynomial.chebyshev import Chebyshev
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter
import distance_pair as experiment
navy, teal, clay, grey, light = '#152D42','#006B69','#AD4527','#455D70','#DBE6E7'
plt.rcParams.update({'pdf.fonttype':42,'font.size':8.5,'font.family':'DejaVu Sans',
    'text.color':navy,'axes.labelcolor':grey,'xtick.color':grey,'ytick.color':grey,
    'axes.spines.right':False,'axes.spines.left':False,'axes.spines.top':False,
    'axes.edgecolor':light,'xtick.major.size':0,'ytick.major.size':0,
    'axes.titlelocation':'left','axes.titleweight':'bold','axes.titlesize':9.4,
    'axes.axisbelow':True,'legend.frameon':False,'axes.labelsize':8.6})
def grid(ax):
    ax.grid(axis='y',color=light,lw=.65)
    ax.tick_params(pad=4)
def save(fig,name):
    fig.savefig(name+'.pdf',bbox_inches='tight',pad_inches=.05)
    plt.close(fig)
with localcontext() as ctx:
    ctx.prec=50
    X=experiment.nodes()
    pair=experiment.fixed_pair(X,48)[0]
    x=np.array(X,float)
    high,low=np.array(pair,float)
target=np.array(experiment.Z[1:],float)
z=np.linspace(0,1.5,15001,dtype=np.longdouble)
def h(y):
    return np.sqrt(y[-1]+(1+z)**3*(np.sqrt(1+np.outer(z*(2+z),x))@y[:-1]))
hh,hl=h(high),h(low)
dif=cumulative_simpson(np.asarray(1/hh-1/hl,dtype=float),x=np.asarray(z,float),initial=0)
assert max(abs(dif[np.rint(10000*target).astype(int)]))<1e-14
fig,ax=plt.subplots(figsize=(6.75,1.98))
grid(ax)
ax.set_title('Distance difference   × 10⁸',pad=10)
ax.plot(z,dif*1e8,color=teal,lw=1.85)
ax.fill_between(z,0,dif*1e8,where=dif>0,color='#D9EDE9')
ax.fill_between(z,0,dif*1e8,where=dif<0,color='#F7E2D8')
ax.axhline(0,color=navy,lw=.8)
ax.scatter(target,np.zeros(5),color=clay,edgecolor='white',s=45,zorder=4)
ax.set_xticks([0,*target],['0','0.1','0.3','0.6','1.0','1.5'])
ax.set_xlim(-.018,1.527);ax.set_xlabel('Redshift of the light sphere')
ax.set_ylim(-.77,2.02);ax.set_yticks([-.5,0,.5,1,1.5])
ax.annotate('Five agreements',xy=(.3,0),xytext=(.16,1.19),
 arrowprops=dict(arrowstyle='->',color=clay),color=clay,fontweight='bold')
save(fig,'front')
fig,(ax,ax2)=plt.subplots(1,2,figsize=(6.75,1.85),gridspec_kw={'wspace':.33})
grid(ax);grid(ax2)
for dat,col,m,label in [(low,navy,'o','Lower vacuum'),(high,clay,'D','Higher vacuum')]:
    ids=dat[:-1]>0
    ax.vlines(x[ids],0,dat[:-1][ids],color=col,lw=2.2)
    ax.scatter(x[ids],dat[:-1][ids],s=25,color=col,marker=m,label=label,zorder=4)
ax.set_title('A   Gas energy fractions');ax.set_xlim(-.04,.795);ax.set_ylim(0,.92)
ax.set_xticks([0,.25,.5,.75]);ax.set_xlabel('Squared speed in units of c²')
ax.legend(loc='upper left',fontsize=7.4,handletextpad=.25,borderaxespad=0)
ax2.set_title('B   Expansion difference   × 10⁶')
ax2.plot(z,(hh-hl)*1e6,color=teal,lw=1.5)
ax2.axhline(0,color=grey,lw=.7);ax2.set_xlabel('Redshift')
ax2.scatter(target,((hh-hl)*1e6)[np.rint(10000*target).astype(int)],s=23,color=clay,zorder=4)
ax2.set_xlim(-.04,1.54);ax2.set_ylim(-1.6,6.9);ax2.set_xticks([0,.5,1,1.5])
save(fig,'pair')
fig,ax=plt.subplots(figsize=(6.75,1.88));grid(ax)
for s,col,mark,label in [(1,navy,'o','No fixed cap below c'),(.75,teal,'s','s = 0.75'),(.25,clay,'^','s = 0.25')]:
    n=np.arange(1,11)
    def width(n):
        p=Chebyshev.basis(n,domain=[0,s])
        return 2/(1-p(1)+4*p.deriv(1)(1)+4*p.deriv(2)(1))
    vals=[width(k) for k in n]
    ax.semilogy(n,vals,color=col,marker=mark,ms=4,lw=1.4,label=label)
    if s==1: assert np.allclose(vals,3/(4*n**2*(2*n**2+1)))
ax.set_xticks(n);ax.set_xlabel('Highest derivative order n');ax.set_yticks(10.**np.arange(-12,1,3))
ax.set_ylabel('Vacuum width');ax.legend(loc='lower left',fontsize=7.7);ax.set_xlim(.85,10.16)
save(fig,'decay')
fig,ax=plt.subplots(figsize=(6.75,2.23));grid(ax)
s=.75
u=np.geomspace(1e-4,1e2,1200)
def width(u,e):
    S=np.sqrt(1+s*u);v=(1+u)**-1.5
    return np.minimum(1,(S-1+2*e)/(S-v))
for e,col,lab in [(0,navy,'Exact'),(.001,teal,'Error 0.001'),(.03,clay,'Error 0.03')]:
    ax.semilogx(u,width(u,e),lw=1.8,color=col,label=lab)
    if e:
        def deriv(u):
            S=np.sqrt(1+s*u);q=1-2*e
            return q-(1+u)**-1.5-(S-q)*3*S/s*(1+u)**-2.5
        star=brentq(deriv,0.,1e5)
        print('s',s,'epsilon',e,'best u',star,'width',width(star,e))
        ax.scatter(star,width(star,e),s=42,color=col,edgecolor='white',zorder=5)
ax.set_xlim(1e-4,1e2);ax.set_ylim(.145,1.075);ax.set_yticks(np.arange(.2,1.1,.2))
ax.set_ylabel('Vacuum width');ax.set_xlabel('Lookback variable u = (1 + z)² − 1')
ax.legend(fontsize=7.7,loc='upper center',bbox_to_anchor=(.70,1.01));ax.set_title('Squared speed cap  s = 0.75')
save(fig,'noise')

# The labels indicate ownership, without positing optimal shell locations.
fig,ax=plt.subplots(figsize=(6.75,1.12))
ax.set_xlim(-.32,5.32);ax.set_ylim(-1.12,1.1);ax.axis('off')
ax.plot([0,5],[0,0],lw=1.4,color=grey)
for i in range(6):
    high=i%2;col=clay if high else teal
    ax.plot([i,i],[0,.36 if high else -.36],color=col,lw=1)
    ax.scatter(i,0,s=62,c=col,marker='D' if high else 'o',edgecolor='white',zorder=4)
    ax.text(i,.63 if high else -.63,'High V' if high else 'Low V',ha='center',va='center',
            color=col,fontsize=8.7,fontweight='bold')
    ax.text(i,-.6 if high else .6,['0',r'$x_1$',r'$x_2$',r'$x_3$',r'$x_4$','s'][i],
            fontsize=11,color=navy,ha='center',va='center')
save(fig,'shells')

# Two radius two-jets in Riemann normal coordinates along null tangents.
# These are quadratic approximations, not an integration of the full metric.
fig=plt.figure(figsize=(7,2.8))
t1=np.linspace(-.45,.45,43)
aa,bb=np.meshgrid(t1,t1)
for k,L in enumerate((0,1.5)):
    ax=fig.add_subplot(1,2,k+1,projection='3d')
    mix=L-.5
    f=lambda a,b: .5*(a-b)-.125*(a*a+b*b)+mix*a*b
    ax.plot_surface(aa,bb,f(aa,bb),cmap='PuBuGn',alpha=.67,antialiased=True,linewidth=.23,
                    edgecolor='#aecacf',vmin=-.56,vmax=.56)
    ax.plot(t1,0*t1,f(t1,0),color=clay,lw=2.7,zorder=7)
    ax.plot(t1*0,t1,f(0,t1),color=navy,lw=2.7,zorder=7)
    ax.view_init(27,-65)
    ax.set_box_aspect((1,1,.78));ax.set_zlim(-.7,.7)
    for a in (ax.xaxis,ax.yaxis,ax.zaxis):
        a.set_ticks([-.4,0,.4]);a.pane.fill=False
        a.pane.set_edgecolor(light)
    ax.tick_params(labelsize=6.3,pad=-3)
    ax.set_xlabel('u',labelpad=-7);ax.set_ylabel('v',labelpad=-8)
    ax.set_title(['A   Λ = 0      mixed term  −0.5 uv','B   Λ = 1.5      mixed term  +1.0 uv'][k],fontsize=8.9,pad=-4,loc='center')
fig.subplots_adjust(wspace=.02,top=.90,bottom=.08,left=.015,right=.98)
save(fig,'crossing')
fig,(a,b)=plt.subplots(1,2,figsize=(6.75,1.92),gridspec_kw={'wspace':.32})
l=np.linspace(-.45,.45,200)
for ax in [a,b]:grid(ax)
a.plot(l,1+l/2-l*l/8,color=clay,lw=1.7,label='Outgoing')
a.plot(l,1-l/2-l*l/8,color=navy,lw=1.7,label='Ingoing')
a.set_title('A   Radius on each ray');a.set_xlabel('Signed affine length')
a.legend(loc='lower center',fontsize=7.5,handlelength=1.2);a.set_ylim(.70,1.24)
L=np.linspace(0,2.25,200)
b.plot(L,1.5-L,color=teal,lw=1.9);b.axhline(0,color=grey,lw=.5)
b.scatter([0,1.5],[1.5,0],color=clay,s=25,zorder=4)
b.scatter([2.25],[-.75],edgecolor=teal,facecolor='white',s=25,zorder=4)
b.set_title('B   Odd third frequency derivative')
b.set_xlabel('Cosmological constant Λ');b.set_xlim(-.08,2.33)
b.set_xticks([0,.75,1.5,2.25])
save(fig,'frequency')


# The present acceleration from density and pressure, without differencing h.
import acceleration
with localcontext() as ctx:
    ctx.prec=68
    X=experiment.nodes()
    cross=acceleration.solve_pair(X,'opposite',56)[0]
fig,ax=plt.subplots(figsize=(6.75,1.92))
grid(ax)
zs=np.linspace(0,.35,601)
aa=(1+zs*1.e-6)**2
for params,col,name in zip(cross,[teal,clay],['Higher vacuum','Lower vacuum']):
    m=np.asarray(params[:-1],dtype=float)
    vac=float(params[-1])
    roots=np.sqrt(1+np.outer(aa-1,x))
    mass=(roots@m)*aa**1.5
    three_p=((1/roots)@(x*m))*aa**2.5
    qs=(mass+three_p-2*vac)/(2*(mass+vac))
    assert abs(qs[0]-float(acceleration.decel(X,params))) < 4.e-16
    ax.plot(zs,qs*1.e7,lw=1.8,color=col,label=name)
    if col==teal:
        assert qs[0]<0<qs[-1]
        root=np.interp(0,qs,zs)
        ax.scatter([root],[0],s=28,color=teal,edgecolor='white',zorder=4)
        print('Sign change at redshift approximately',root*1.e-6)
ax.axhline(0,color=navy,lw=.8)
ax.set_xlim(0,.35)
ax.set_xlabel('Redshift   × 10⁶')
ax.set_ylabel('q(z)   × 10⁷')
ax.legend(loc='upper left',frameon=False,fontsize=7.8,ncol=2)
ax.set_ylim(-1.45,7.2)
save(fig,'acceleration')

