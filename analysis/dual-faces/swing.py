"""Z3: brightness only: pairs 1 2 3, 3 4 1, and how soon their start slips.  PYTHON -B swing.py WORK OLDWORK LUTS"""
import sys, os, numpy as np; from place import groups, BOX
W,O=(sys.argv+["",""])[1:3]; np.set_printoptions(precision=3,suppress=True,linewidth=220); Y=np.array([.299,.587,.114])
def q(T,r=.3):
    y=T@Y if T.ndim==3 else T; y=y-y.mean(1,keepdims=True); s=np.sqrt((y**2).sum(1)); y=y/np.maximum(s,1e-9)[:,None]; ok=(s>r)[:-1]&(s>r)[1:]; a,b=y[:-1],y[1:]; x=a[:,0]*b[:,2]+a[:,2]*b[:,0]-a[:,0]*b[:,0]-a[:,2]*b[:,2]; return x,ok
def show(n,T,r=.3,L=40):
    x,ok=q(T,r); m=x[ok].mean(); e=x[ok].std()/ok.sum()**.5; z=np.where(ok,x-m,0); c=np.array([(z[k:]*z[:len(z)-k]).sum()/max((ok[k:]&ok[:len(ok)-k]).sum(),1) for k in range(1,L+1)]); ce=z[ok].var()/ok.sum()**.5
    print("%-62s %7d | mean q %.4f +- %.4f | swing 1-12"%(n[:62],len(T),m,e),c[:12],"| 21-24",c[20:24],"| error %.4f"%ce); return m,c
if __name__=="__main__":
    D=groups(W,"dual"); print("DATA"); show("DUAL",D); show("DUAL first half",D[:98560]); show("DUAL second half",D[98560:]); show("DUAL, places turned round by one",D[:,[1,2,0]]); show("DUAL, places 2 and 3 exchanged",D[:,[0,2,1]]); show("DUAL, spread over 1 level",D,1.); show("loose points, after the video",np.load(W+"/dual-loose.npy")); F=groups(W,"fend"); show("FEND",F)
    for k in ("ctl7","ctl8"): show("Remesh, one triangle a square, "+k,np.load(f"{W}/dual-{k}.npy"))
    z=np.load(O+"/old-chains.npz"); f=np.array(BOX["dual"][2]); print("CHAINS OF 2.79b, true places")
    for i,n in enumerate(z["names"]):
        if "Remesh 8" in n and "STL" not in n: continue
        V,T=z[f"V{i}"]*100*f,z[f"T{i}"]; show(str(n),V[T].astype(float),.05)
