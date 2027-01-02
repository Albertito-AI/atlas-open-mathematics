"""Five figures for the paper. Run after paired.py. Dependencies in requirements.txt."""
import os
os.environ.setdefault("SOURCE_DATE_EPOCH","1798416000")
import matplotlib
matplotlib.use("Agg")
import numpy as np
from matplotlib import pyplot as pl
from matplotlib.colors import LinearSegmentedColormap
from scipy.integrate import quad
from scipy.special import kve
import ruler
navy="#132e46";green="#006f6d";red="#ac4523";surf="#e8f3f0";grey="#4e6678"
pl.rcParams.update({'font.size':9,'text.color':navy,'xtick.color':grey,'ytick.color':grey,'axes.labelcolor':navy,
 'axes.edgecolor':grey,'axes.titleweight':'bold','axes.titlelocation':'left','axes.spines.top':False,'axes.spines.right':False,
 'axes.labelsize':8.7,'axes.titlesize':9.4,'axes.grid':True,'grid.color':'#d6e2e5','grid.linewidth':.45,
 'axes.axisbelow':True,'pdf.fonttype':42,'xtick.labelsize':8,'ytick.labelsize':8})
def save(name):
 pl.savefig(name+'.pdf',bbox_inches='tight',pad_inches=.055);pl.close()
fig,ax=pl.subplots(figsize=(7.35,2.74))
p=np.geomspace(.02,3,400);mu=np.linspace(-1,1,370)
# A freely transported unit monopole in a dust background H=(1+z)^1.5
b=np.array([quad(lambda t:t**(-1.5)/np.sqrt(1+(t*q)**(-2)),1,5)[0] for q in p])
z=np.cos(14*mu[:,None]*b)
cm=LinearSegmentedColormap.from_list('archive',[red,'#de9068','#fffcf1','#61afa7',green])
ax.grid(False)
im=ax.pcolormesh(p,mu,z,shading="auto",cmap=cm,rasterized=True)
ax.set_xscale("log");ax.set_xticks([.02,.05,.1,.25,.5,1,2,3],["0.02","0.05","0.1","0.25","0.5","1","2","3"])
ax.set_xlabel('Comoving momentum divided by rest mass');ax.set_ylabel('Direction cosine')
ax.set_title('One mode, resolved in both momentum and direction')
bar=fig.colorbar(im,ax=ax,pad=.018,aspect=17);bar.set_label('Real amplitude')
save('opening')
# v6 sound integral. Use the early scale factor range where direct subtraction is accurate.
a=np.geomspace(1e-10,9e-7,500)
Q=[]
for j in range(2):
 g=float(ruler.R)+.05*a+float(ruler.V[j])*a**4
 for tau,mass in ruler.GAS[j]:
  g+=float(mass)*a*a*kve(1,a*a/(4*float(tau)))/np.sqrt(2*np.pi*float(tau))
 Q.append(g)
r,l=np.sqrt(Q);delta=(Q[1]-Q[0])/(np.sqrt(3*(1+675*a))*r*l*(r+l))
fig,ax=pl.subplots(figsize=(7.25,1.94));ax.semilogx(a,delta*1e5,color=green,lw=2);ax.fill_between(a,0,delta*1e5,color=surf)
ax.set_xlabel('Scale factor a');ax.set_ylabel('Integrand gap × $10^5$')
ax.axhline(0,color=navy,lw=.6)
ax.text(1.8e-10,.12,'Higher vacuum minus lower vacuum',color=green,va='bottom')
save('ruler')
fig,axes=pl.subplots(1,2,figsize=(7.25,1.79),layout='constrained')
t=np.linspace(-1,1,401);f=1.5*t*t-.5
for ax,y,title in zip(axes,[f,f*(t*t-1/3)],['A.   Two sign changes','B.   After subtracting the secant']):
 ax.axhline(0,c=navy,lw=.7);ax.plot(t,y,c=navy,lw=1.4);ax.fill_between(t,0,y,where=y>=0,color='#abdad4');ax.fill_between(t,0,y,where=y<0,color='#f8c3a8')
 for x in [-1/np.sqrt(3),1/np.sqrt(3)]:ax.axvline(x,c=grey,ls=':',lw=1)
 ax.set_title(title);ax.set_xlabel('Centred bin coordinate')
save('zeros')
rows=open('paired.txt').readlines()[4:10]
sh,p,q=np.array([[float(i) for i in row.split()] for row in rows]).T
fig,ax=pl.subplots(figsize=(7.3,1.7));ax.bar(np.arange(6),p,width=.6,color=green,label='P');ax.bar(np.arange(6),q,width=.6,color=red,label='Q')
ax.set_xticks(np.arange(6),[str(i)+'/12' for i in range(1,12,2)])
ax.legend(frameon=False,ncol=2);ax.set_ylabel('Energy fraction');ax.set_xlabel('Squared speed divided by its ceiling')
save('shells')
fig,axes=pl.subplots(1,2,figsize=(7.35,2.21),layout='constrained')
x=np.linspace(-1,1,801)
axes[0].plot(x,x*x*np.sinc(x/np.pi/2)*np.cos(1.5*x),lw=2,color=green)
axes[0].set_title('A.   Real part of the added signal');axes[0].set_ylabel('Absolute units × $10^6$');axes[0].set_xlabel('Real direction cosine')
v=np.linspace(0,22,200)
axes[1].plot(v,1e-6*np.exp(v),lw=2,c=red);axes[1].set_yscale('log');axes[1].axhline(1,c=navy,ls=':')
axes[1].set_title('B.   Added signal / original signal');axes[1].set_xlabel('Imaginary direction coordinate')
save('continuation')
