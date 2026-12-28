"""Six plots. All coordinates come from explicit equations or the bundled data."""
import os
os.environ.setdefault('SOURCE_DATE_EPOCH','1798416000')
import matplotlib
matplotlib.use("Agg")
import numpy as np
from matplotlib import pyplot as p
from scipy.integrate import quad
import sky
ink,green,red,grey,lite='#152D42','#006B69','#A44225','#445B6C','#D7E5E4'
p.rcParams.update({'pdf.fonttype':42,'font.size':9,'text.color':ink,'axes.labelcolor':grey,
'xtick.color':grey,'ytick.color':grey,'axes.spines.right':False,'axes.spines.left':False,
'axes.spines.top':False,'axes.edgecolor':lite,'xtick.major.size':0,'ytick.major.size':0,
'axes.titlelocation':'left','axes.titleweight':'bold','axes.titlesize':9.4,
'axes.axisbelow':True,'legend.frameon':False,'axes.labelsize':8.6})
def fig(h=2.15,n=1):
    f,a=p.subplots(1,n,figsize=(6.65,h),squeeze=False)
    for ax in a[0]: ax.grid(axis='y',color=lite,lw=.6)
    return (f,*a[0])
def save(f,name):
    f.tight_layout(pad=.4,w_pad=1.6)
    f.savefig(name+'.pdf',bbox_inches='tight',pad_inches=.06)
    p.close(f)
def dust(q,z):
    return quad(lambda x:(1+2*(1+q)*((1+x)**3-1)/3)**(-.5),0,z,epsabs=1e-13)[0]
Z,M,V=[np.array(list(map(float,t))) for t in (sky.Z,sky.M,sky.V)]
d=np.array([dust(0,z) for z in Z])
ratio=M/d
K=sum(M*d/V)/sum(d*d/V)
f,a=fig(2.43)
a.set_title("Six transverse distances    /    The test of present deceleration",pad=13)
a.axhline(K,color=red,ls='--',lw=1.4)
a.text(1.56,K+.17,'Best nonaccelerating fit',color=red,fontsize=8.2)
a.errorbar(Z,ratio,yerr=np.sqrt(V)/d,fmt='o',color=green,capsize=3,ms=6,lw=1.4)
a.set(xticks=Z,xlim=(.39,2.48),xlabel='Redshift',ylabel='Measured ratio / reference distance')
save(f,"sky")
f,a=fig(2.23)
a.set_title("The leading symmetric sign ambiguity    /    Five exact distances",pad=10)
x=np.linspace(-9,-2,100)
a.plot(x,np.log10(3.45894580898e-5)+10*x,lw=2,color=green)
a.scatter([-3],[np.log10(3.458926e-35)],s=44,c=red,zorder=4)
a.annotate("Computed pair",( -3,np.log10(3.458926e-35)),(-4.25,-56),arrowprops=dict(arrowstyle='->',color=red),color=red)
a.set(xlabel=r'$\log_{10}$ (maximum speed / light speed)',ylabel=r'$\log_{10}|q_0|$')
save(f,"cold")
f,a=fig(2.04)
x=np.arange(6); w=np.array([1,5,10,10,5,1])*.0385341666666667
for i,c,label in [(0,red,'P   Deceleration'),(1,green,'Q   Acceleration')]:
    a.bar(x[i::2],w[i::2],width=.68,color=c,label=label)
a.legend(ncol=2,loc='upper center',bbox_to_anchor=(.5,1.27))
a.set(xticks=x,xticklabels=[str(1+2*i)+'/12' for i in x],xlabel=r'Component variance / $10^{-14}$',ylabel='Present energy fraction',ylim=(0,.43))
save(f,"mixture")
f,a=fig(2.05)
z=np.linspace(0,1.55,120)
for q,c in [(.002,green),(.0042103754523,ink),(.007,red)]:
    a.plot(z,[1000*(dust(-q,i)-dust(q,i)) for i in z],color=c,label=r'$|q_0|$ = '+str(round(q,5)),lw=1.8)
a.axhline(2,color=grey,ls='--')
a.legend(ncol=3,loc='upper center',bbox_to_anchor=(.5,1.27))
a.set(xlabel='Redshift',ylabel=r'$10^3$ × distance gap',xticks=[0,.1,.3,.6,1,1.5],xlim=(0,1.5))
save(f,'dust')
f,a,b=fig(2.34,2)
z=np.linspace(0,.012,900)
t=z/.01; j=np.maximum(1-t,0)
dh=(.68+.32*(1+z)**3)**(-.5)
ddh=-.48*(1+z)**2*dh**3
pert=-.31*.01**2*t*t*j**5
dp=dh-.31*.01*t*j**4*(2-7*t)
ddp=ddh-.62*j**3*(1-12*t+21*t*t)
a.axhline(0,c=grey,lw=.7)
a.plot(z,-1-(1+z)*ddp/dp,c=red,lw=2,label='Modified')
a.plot(z,-1-(1+z)*ddh/dh,c=green,ls='--',lw=1.8,label='Reference')
a.set_title('A   Present sign reversed',pad=9); a.set(ylabel='Deceleration parameter',ylim=(-.8,.21))
a.legend(fontsize=7.5,loc='upper right')
b.plot(z,1e6*pert,lw=2,c=red)
b.set_title('B   Distances rejoin exactly',pad=9); b.set(ylabel=r'$10^6(D-D_*)$')
for ax in (a,b):
    ax.set(xlabel='Redshift',xticks=[0,.005,.01],xlim=(0,.012))
save(f,"reversal")
f,a=fig(2.34)
a.set_facecolor('#F3F7F7');a.set_yticks([]);a.grid(False)
a.set(xlim=(-.8,.26),ylim=(-.43,1.25),xticks=[-.8,-.6,-.4,-.2,0,.2],xlabel='Present deceleration parameter')
a.axvline(0,c=ink,lw=.9,ls='--')
a.text(-.78,1.04,'ACCELERATION',color=green,fontsize=8,weight='bold')
a.text(.24,1.04,'DECELERATION',color=red,fontsize=8,weight='bold',ha='right')
a.plot([-.636995058,-.3677529134],[.45,.45],c=green,lw=7,solid_capstyle='round')
a.text(-.502,.68,'Six measurements   /   cold matter',ha='center',fontsize=8.6,color=green,weight='bold')
for x in [-.637,-.368]:
    a.text(x,.19,f'{x:.3f}'.replace('-','−'),ha='center',fontsize=8.2,color=green)
a.scatter([-.52,.1],[.45,.45],s=62,color=[ink,red],edgecolor='white',zorder=5)
a.annotate('',(.1,.54),(-.52,.55),arrowprops=dict(arrowstyle='->',connectionstyle='arc3,rad=.22',color=red,lw=1.1))
a.text(.1,.19,'+0.10',ha='center',fontsize=8.3,color=red)
a.text(-.27,-.20,'The same six predictions admit a sign reversal when pressure can change freely.',fontsize=8.1,ha='center')
save(f,'opening')
