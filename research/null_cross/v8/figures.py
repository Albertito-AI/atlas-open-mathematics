"""Vector illustrations for both papers. Generates controls.json for the offline laboratory."""
import os,json
os.environ.setdefault("SOURCE_DATE_EPOCH","1798416000")
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
import numpy as np
import mpmath as mp
from hydrogen import run,R
from experiments import angular,radius
mp.mp.dps=54
ink,sea,clay,mist='#152d42','#006b69','#a44225','#d9e0e4'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.2,'text.color':ink,'axes.edgecolor':mist,
 'axes.labelcolor':ink,'axes.spines.top':False,'axes.spines.right':False,'xtick.color':ink,'ytick.color':ink,
 'axes.titlesize':10,'axes.titleweight':'bold','legend.fontsize':8.25,'legend.frameon':False,'axes.titlepad':9,
 'lines.linewidth':2.1,'axes.grid':True,'grid.color':'#e0e6e9','grid.linewidth':.55,'axes.axisbelow':True})
def save(f,name):
    f.tight_layout(pad=.6,w_pad=1.8)
    f.savefig(name+'.pdf',bbox_inches='tight',pad_inches=.04)
    plt.close(f)
def title(a,t):a.set_title(t,loc='left',color=ink)
f,(a,b)=plt.subplots(1,2,figsize=(7.65,2.57))
zs=np.arange(700,1501,5);out={'z':zs.tolist(),'X':[],'r':[]}
tables=[]
for i,(d,col,sty) in enumerate([(.3,sea,'-'),((2-4*R)/3,clay,'--')]):
    sol,rs=run(d)
    v=sol(zs+1)[0]
    tables.append(v)
    a.plot(zs,v,sty,color=col,label=('Accelerating','Coasting')[i])
    out['X'].append(v.round(8).tolist());out['r'].append(rs.tolist())
a.legend(loc='upper left');a.set(xlabel='Redshift',ylabel='Free electron fraction',ylim=(-.03,1.05),xlim=(700,1500))
title(a,'01   Two expansion histories')
b.fill_between(zs,0,tables[1]-tables[0],color=sea,alpha=.15);b.plot(zs,tables[1]-tables[0],color=sea)
title(b,'02   Difference in the electron fraction');b.set(xlabel='Redshift',ylabel='Coasting minus accelerating',xlim=(700,1500))
save(f,'first')
f,(a,b)=plt.subplots(1,2,figsize=(7.65,2.85))
ells=np.unique(np.int64(np.geomspace(2,512,90)))
v=np.array([angular(int(l)) for l in ells])
a.plot(ells,v[:,0],color=sea);a.set(xlabel='Angular order',ylabel='Log₁₀ of absolute transfer');title(a,'01   A fading signal')
b.axhline(6,color=ink,linestyle=':',linewidth=1.4,label='True value')
b.semilogx(ells,v[:,1],color=clay,label='Raw root')
b.semilogx(ells,v[:,2],color=sea,label='Corrected root')
b.set(xlabel='Angular order (log scale)',ylabel='Recovered product');b.legend(loc='lower right')
title(b,'02   Distance from a root');save(f,'orders')
f,(a,b)=plt.subplots(1,2,figsize=(7.65,2.85))
s=np.linspace(.26,3,181);e=.28;l=.25
for j,(p,c) in enumerate([(e,sea),(-e,clay)]):
    curve=lambda z:((1+z)**p-1)/p
    a.plot(s,curve(s),color=c,label=['Accelerating','Decelerating'][j])
    b.plot(s,(1-curve(l)/curve(s))/(1-curve(l)/curve(1)),color=c,ls=['-','--'][j],lw=[3.1,1.4][j])
a.legend();a.set(xlabel='Source redshift',ylabel='Comoving distance')
b.set(xlabel='Source redshift',ylabel='Shear relative to source at z = 1');title(a,'01   Different distances');title(b,'02   Identical normalised shear')
save(f,'screen')
f,a=plt.subplots(figsize=(7.6,2.75))
for e,c,sty in [(0,ink,'-'),(.001,sea,'--'),(.02,clay,'-.')]:
    a.semilogy(range(21),[radius(i,e) for i in range(21)],color=c,linestyle=sty,label='Exact' if not e else 'Error ≤ '+str(e))
a.set(xlabel='Number of coordinates requested',ylabel='Worst possible error',xticks=np.arange(0,21,2),xlim=(0,20))
a.legend(ncol=3,loc='lower left')
save(f,'radius')
f,a=plt.subplots(figsize=(7.6,2.76))
a.set_xlim(-1.12,1.12);a.set_ylim(-1.04,1.04)
a.set_aspect('auto')
for s in a.spines.values():s.set_visible(False)
a.set_xticks([]);a.set_yticks([])
for j,centre in enumerate([-.74,0,.74]):
    ang=np.linspace(0,2*np.pi,500)
    x=.293*np.cos(ang);y=.759*np.sin(ang)
    a.fill(x+centre,y,color='#ecf4f3')
    a.plot(x+centre,y,color=sea,lw=.95)
    a.plot([centre-.293,centre+.293],[0,0],color=ink,ls=':',lw=1)
    a.text(centre,.922,['One reading','A second reading','An error interval'][j],ha='center',va='center',weight='bold')
    for m in ([-.16,0,.16] if j==0 else [-.1]):
        t=np.sqrt(1-(m/.293)**2)*.759
        a.plot([centre+m]*2,[-t,t],color=sea,lw=1.35)
    if j==0:
        a.scatter([centre]*2,[-.44,.44],color=[clay,sea],s=42,zorder=3)
    if j>0:
        a.plot([centre-.21,centre+.271],[-.468,.261],color=clay,lw=1.45)
        if j==1:a.scatter([centre-.1],[-.301],s=38,color=ink,zorder=5)
        if j==2:
            a.fill([centre-.16,centre-.16,centre-.04,centre-.04],[-.59,-.19,-.01,-.41],color=clay,alpha=.37)
    a.text(centre,-.943,['Same value, opposite signs','A smaller set of candidates','A range of possible values'][j],fontsize=8,ha='center')
save(f,'identity')
open('controls.json','w').write(json.dumps(out))

