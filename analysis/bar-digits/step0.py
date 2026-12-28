"""The shapes of BROTHER by the fixed program, all videos and the two halves.   PY -B analysis/bar-digits/step0.py SOURCE WORK > analysis/bar-digits/step0.txt"""
import sys; sys.path.insert(0,"analysis/bar-digits"); from measure import *; y=np.load(sys.argv[1]+"/brother.y.npy",mmap_mode="r"); v=np.arange(len(y))//180; D={}
for name,m in (("all",v>=0),("odd",v%2==1),("even",v%2==0)):
    d=read(y[m]); o=np.lexsort(d["R"].T[::-1]); print(f"{name}: {d['lines']} lines, {len(o)} shapes")
    for u in o: print("   levels",d["R"][u].round(1).tolist(),f"share {d['share'][u]:.3f}  width {d['width'][u]:+.3f} px  next mark's left column {d['E'][u]:+.1f}")
    D[name+"_R"],D[name+"_w"],D[name+"_n"],D[name+"_E"]=d["R"][o],d["width"][o],d["share"][o],d["E"][o]
np.savez(sys.argv[2]+"/real.npz",**D)
s=strip(y); i=full(s); L=((s[i][:,2:4,:24]>124).sum(2)).max(1); print("last light column:",np.bincount(L)[17:23].tolist(),"for 17 to 22 | light beyond column 18, spread between lines",round(float((((s[i][:,2,18:23]-16)/216).sum(1)).std()),3),"px")
