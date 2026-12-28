"""Pieces of the restored ⊕BROTHER soundtracks, the fixed emphasis, and the references. python -B prep.py REFS.pkl (refs.pkl of analysis/snb-overlay)"""
import csv, collections; from lib import *
R={k:np.stack([restore(c) for c in low(k)]) for k in BRO}; [np.save(W/f"rest-{k}.npy",v) for k,v in R.items()]
from scipy.signal import welch
p=np.mean([welch(c/c.std(),FS,nperseg=1024)[1] for v in R.values() for c in v],0); f=np.fft.rfftfreq(1024,1/FS); hf,hg=gain(); h=np.interp(f,hf,hg)
wien=h**2/(h**2+.03); e=wien*((f>=60)&(f<=2300))/np.sqrt(np.convolve(np.pad(p,4,mode="edge"),np.ones(9)/9,"valid")+1e-4*p.max()); np.savez(W/"emph.npz",f=f,e=e/e.max())
rows=[r for r in csv.reader(open(P/"analysis/sn-samples/sounds-BR.tsv"),delimiter="\t")]; ID={19:2,12:4,18:5}; g={}; T=collections.Counter(); A=collections.Counter()
for k,s,a,d,q,l in rows:
    k=int(k[2:]); k=ID.get(k,k); a,d=float(a),float(d); A[k]+=d
    if q=="short": continue
    T[k]+=d; cls="eight" if k in EIGHT else str(k); g.setdefault((cls,q),[]).append((d,k,s,a))
S=[]
for (cls,q),v in g.items():
    d,k,s,a=max(v); L=next((x for x in (.3,.2,.15,.1) if d>=x-.005),None)
    if L: S.append(dict(cls=cls,group=q,k=k,side=s,a=a,d=d,L=L,n=len(v),time=sum(x[0] for x in v),tracks=sorted({x[1] for x in v})))
pickle.dump(S,open(W/"pieces.pkl","wb")); print("sounds not called short, share of the time:",{k:round(T[k]/A[k],2) for k in BRO}); print("pieces (one for each group):",collections.Counter(x["cls"] for x in S),collections.Counter(x["L"] for x in S))
K=pickle.load(open(sys.argv[1],"rb")); pickle.dump([dict(k=r["k"],c=r["c"],a=r["a"],file=r["file"],clock=r["clock"],x=np.asarray(r["x"],np.float32)) for r in K],open(W/"refs.pkl","wb")); print(len(K),"references",collections.Counter((r["k"][:2],r["file"]) for r in K))
