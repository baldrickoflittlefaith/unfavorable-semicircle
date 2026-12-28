"""1t: which list of files do EL and RIA follow?  Use: python3 -B el_ria.py FOLDER > el_ria.txt"""
import sys,itertools; sys.path.insert(0,"analysis/mnat-round3"); from net import *; from seqs import *; S={n:np.array(v) for n,v in seqs().items() if n in ("EL","RIA")}
def tri(v): t=np.arange(55,len(v)); t=t[(v[t]>=0)&(v[t-55]>=0)&(v[t-34]>=0)]; return v[t],v[t-55],v[t-34]
T={n:tri(v) for n,v in S.items()}
def bad(p,T,Q): d=(p[T[0]]-p[T[1]]+p[T[2]])%Q; c=np.bincount(d,minlength=Q); s=c+np.roll(c,1); k=int(s.argmax()); return len(d)-int(s[k]),k
base={"digits first":list(range(36)),"letters first":list(range(10,36))+list(range(10))}; out=[]
for nm,b in base.items():
    for x in range(4):
        Q=36+x
        for e in itertools.combinations(range(Q),x):
            free=set(e); places=[i for i in range(Q) if i not in free]; p=np.zeros(36,int); p[b]=places; r=[bad(p,T[n],Q) for n in ("EL","RIA")]; out.append((r[0][0]+r[1][0],r[0][0],r[1][0],r[0][1],r[1][1],nm,Q,e))
out.sort(key=lambda o:(o[0],o[6])); print("triples EL",len(T["EL"][0]),"RIA",len(T["RIA"][0]),"; lists tried",len(out)); [print("broken: both, EL, RIA; turn EL, RIA; order; files; free places",o) for o in out[:8]]
print("best with each number of files:",[(Q,min(o[0] for o in out if o[6]==Q)) for Q in (36,37,38,39)])
