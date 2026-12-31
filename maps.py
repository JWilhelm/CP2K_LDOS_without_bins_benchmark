"""maps.py <folder> <output.npz>: x, y (from the file names, Angstrom), LDOS(E) of all files of one run; names with **** get y = 9.995"""
import sys,os,re,numpy as np
d,o=sys.argv[1:]; F=sorted(f for f in os.listdir(d) if f.startswith("LDOS_SCF_at")); X=[];L=[]
for f in F:
    X.append([(float(t) if "*" not in t else 9.995) for t in re.findall(r"_([-\d.*]+)_A",f)]); t=np.array([l.split()[:2] for l in open(d+"/"+f).read().split("\n")[1:] if l.strip()],float); L.append(t[:,1])
X=np.array(X); np.savez_compressed(o,xy=X,ldos=np.array(L,dtype=np.float32),energy=t[:,0]); print(d,len(F),"files, x",X[:,0].min(),X[:,0].max(),"y",X[:,1].min(),X[:,1].max(),"energies",t[0,0],t[-1,0],len(t))
