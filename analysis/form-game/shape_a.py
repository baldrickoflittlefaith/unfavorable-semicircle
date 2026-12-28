"""1c. Which shape has set A? python3 -B shape_a.py FORM2.npy TMP     (needs TMP/A.npy, A2.npy from edges.py)"""
import sys; from common import *; import scipy.ndimage as nd; T=sys.argv[2]; np.set_printoptions(precision=3,suppress=True,linewidth=220)
for n,f in (("large","A.npy"),("half size","A2.npy")):
    Q=np.load(T+"/"+f); s=Q.std(); d=np.array([r(Q[i],Q[i+1]) for i in range(33)]); print(n,"neighbours:",d,"\n   middle %.3f; cuts after picture"%np.median(d),[int(i)+1 for i in np.flatnonzero(d<np.median(d)/2)])
    c=(Q[1:]*Q[:-1]).mean(0).reshape(-1,16).mean(1)/s**2; o=[(r(c[:-l//16],c[l//16:]),l) for l in range(256,4353,16)]; o.sort(reverse=True); print("   likeness map, row length: smoothest",[(round(a,3),l) for a,l in o[:6]],"middle %.3f, 99%% %.3f"%(np.median([a for a,_ in o]),np.percentile([a for a,_ in o],99)))
    a,b=(q.reshape(-1,16).mean(0) for q in (Q[::2],Q[1::2])); m=(a+b)/2; e=(a-b)/2; print("   mean by place in 16:",m,"\n   part that repeats after 8: %.3f, part that changes sign after 8: %.3f, odd against even pictures (luck) %.3f"%(((m[:8]+m[8:])/2).std(),((m[:8]-m[8:])/2).std(),e.std()))
C=np.load(T+"/cd.npz")["C"].reshape(-1,16).mean(0); print("same for set C (known 16): repeats %.3f, changes sign %.3f"%(((C[:8]+C[8:])/2).std(),((C[:8]-C[8:])/2).std()))
