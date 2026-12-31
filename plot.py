"""plot_bins.py: LDOS maps of hBN with a pair of carbon atoms from results/*.npz (made by maps.py)"""
import numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
plt.rcParams.update({"font.family":"Liberation Sans","font.size":9,"mathtext.fontset":"custom","mathtext.it":"Liberation Sans:italic","mathtext.rm":"Liberation Sans"})
A=np.array([20.032,0]); B=np.array([-10.016,17.348]); cell=np.array([0*A,A,A+B,B,0*A]); C1=(A+B)/4; C2=C1+[0,1.4457]
P=[("reference","(a) Reference: 27×27 bins"),("before_4","(b) No bins, current CP2K master, 4 processes: a quarter of the files"),("pr_4","(c) No bins, this pull request, 4 processes")]
d={n:np.load(f"results/{n}.npz") for n,_ in P+[("before_1","")]}; e=d["reference"]["energy"]; i=int(np.argmin(abs(e-EHOMO))) if "EHOMO" in globals() else int(np.argmax(d["reference"]["ldos"].max(0)/d["reference"]["ldos"].mean(0).clip(1e-4)))
print("energy",e[i]); m=100*np.percentile(d["pr_4"]["ldos"][:,i],99.7)
fig,ax=plt.subplots(3,1,figsize=(4.9,5.9),sharex=True,layout="constrained")
for a,(n,t) in zip(ax,P):
    x=d[n]["xy"]; a.plot(*cell.T,color="black",lw=.8,label="Cell"); a.grid(True,color="0.85",lw=.5); a.set_axisbelow(True)
    s=a.scatter(x[:,0],x[:,1],c=100*d[n]["ldos"][:,i],s=9 if n=="reference" else .25,marker="s",lw=0,cmap="magma_r",vmin=0,vmax=m,rasterized=True)
    a.plot(*np.array([C1,C2]).T,"+",color="tab:blue",ms=7,mew=1.2,label="C atoms"); a.set_title(t,loc="left",fontsize=9); a.set_aspect("equal"); a.set_xlim(-46,21); a.set_ylim(-10,19); a.set_ylabel("$y$ (Å)"); a.xaxis.set_major_locator(MultipleLocator(10)); a.yaxis.set_major_locator(MultipleLocator(10))
    print(n,len(x),"files, maximum at",x[d[n]["ldos"][:,i].argmax()])
print("before_1 maximum at",d["before_1"]["xy"][d["before_1"]["ldos"][:,i].argmax()],"C atoms",C1,C2)
ax[0].legend(frameon=True,fancybox=False,edgecolor="black",facecolor="white",framealpha=1,loc="lower left"); ax[2].set_xlabel("$x$ (Å)")
fig.suptitle("hBN monolayer (8×8 cell) with two C atoms",fontsize=9); fig.colorbar(s,ax=ax,label="LDOS of the carbon state (1/(eV nm²))",shrink=.6,ticks=MultipleLocator(1)); fig.savefig("hBN.png",dpi=200)
