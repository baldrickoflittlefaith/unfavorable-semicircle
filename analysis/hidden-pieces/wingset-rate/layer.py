"""layer.py : how strong the pattern is while each layer sounds (CHECKS.txt, LAYERS). Uses the curve named in rate-*.jsonl."""
import json; from lib import *
R={}; [R.update({json.loads(l)["name"]:json.loads(l)}) for f in sorted(H.glob("rate-*.jsonl")) for l in open(f)]
def pat(v,ph,blk,nb,nB=24):
    b=(ph*nB).astype(int); S=np.bincount(blk*nB+b,v,nb*nB).reshape(nb,nB); N=np.bincount(blk*nB+b,minlength=nb*nB).reshape(nb,nB); s=(S.sum(0)-S)/np.maximum(N.sum(0)-N,1); return S,N,s-s.mean(1,keepdims=True)
def groups(v,masks):
    t=(np.arange(len(v))+.5)*16; blk=(t/SR/4).astype(int); nb=blk[-1]+1; nB=24; _,_,s=pat(v,t/L0%1,blk,nb); D={}
    for k,m in masks.items():
        o=[]
        for p in np.r_[L0,NUL[:300]]: b=(t[m]/p%1*nB).astype(int); q=s[blk[m],b]; o.append((v[m]*q).sum()/(q*q).sum())
        D[k]=(o[0],np.std(o[1:]))
    return D
def say(a,b):
    (x,ex),(y,ey)=a,b; big,eb,sm,es=(x,ex,y,ey) if x>=y else (y,ey,x,ex)
    if big>3*eb and sm<big/3 and sm+2*es<big*2/3: return "LIMITED to "+("first" if x>=y else "second")
    return "THROUGHOUT" if big>3*eb and sm>3*es and sm>=big/3 else "UNDECIDED"
f=tab["one-offs/wingset"]; names=[("one-offs/wingset",P/f[5])]+[("made/"+q.stem,q) for q in sorted((H/"made").glob("L*.webm"))]
for m,f in names:
    r=R[m]; x=load(f,SR,1); C=curves(x,SR); v=C[r["curve"]]; t=(np.arange(len(v))+.5)*16/SR; I=lambda *p:np.any([(t>=a)&(t<b) for a,b in p],0); G2=I((76,128))
    K={"G2":G2,"G1":I((2,46),(61,74),(128,141.5)) if "wingset" in m else I((2,74),(128,141.5))}
    if "wingset" in m:
        K["G3"]=I((46,61)); e=sosfiltfilt(butter(3,[1000,3000],"band",fs=SR,output="sos"),x)**2; h=882; e=e[:len(e)//h*h].reshape(-1,h).mean(1); q=10*np.log10(e+1e-12); lo=q<np.median(q)-20; lo=lo[np.minimum((t*50).astype(int),len(lo)-1)]; K["pauses"]=lo&I((2,141.5)); K["rest"]=~lo&I((2,141.5)); print("pauses fill %.0f%%"%(100*K["pauses"].sum()/I((2,141.5)).sum()))
    D=groups(v,K); print("%-20s curve %-10s M rank %4d %s | %s | G2/G1 %.2f: %s"%(m,r["curve"],r["Mr"],"present" if r["Mr"]<=2 else "absent ","  ".join("%s %.2f +- %.2f"%(k,*q) for k,q in D.items()),D["G2"][0]/D["G1"][0],say(D["G2"],D["G1"])),flush=True)
    if "wingset" in m: print("   G3 against G1:",say(D["G3"],D["G1"]),"| pauses against rest:",say(D["pauses"],D["rest"]))
