"""Finds the start of .NET's Random behind the letters of a series.  Use: python3 -B starts.py SEEDPROGRAM NAME [kinds] [first place, last place added]"""
import sys,subprocess,numpy as np; sys.path.insert(0,"analysis/mnat-round3"); from net import *; from seqs import *
exe,nm=sys.argv[1:3]; Q=int(sys.argv[3]) if len(sys.argv)>3 else 36; a,b=(sys.argv[4:6] if len(sys.argv)>5 else ("0","0")); v=seqs()[nm]
f=int(np.flatnonzero(v>=0)[0]); held=np.flatnonzero(v>=0); 
while (v[f:f+60]>=0).sum()<40: f=int(held[held>f][0])
w=v[f:f+60]; w=w[:int(np.flatnonzero(np.cumsum(w>=0)==40)[0])+1]; A,B,_=coefs(f+len(w)+int(b)+1); A,B=A[f:],B[f:]
i=f"{Q} {len(w)}\n"+" ".join(map(str,w))+"\n"+"\n".join(f"{x} {y}" for x,y in zip(A,B)); r=subprocess.run([exe,a,b],input=i,capture_output=True,text=True); print(nm,"from number",f,"|",r.stdout.strip() or r.stderr.strip().split("\n")[-1],flush=True)
for l in r.stdout.strip().split("\n"):
    if not l: continue
    S=int(l.split()[3]); s=int(l.split()[1]); P=(run(S,len(v)+s+10).astype(np.int64)*Q//M)[s:s+len(v)]; k=v>=0; bad=np.flatnonzero(k&(P!=v)); print("   all:",int((P==v)[k].sum()),"of",int(k.sum()),"; not used:",int((P==v)[k].sum())-40,"of",int(k.sum())-40,"; moved by one:",int((P[1:]==v[:-1])[k[:-1]].sum()),"; differing",[(int(j),AL[v[j]],AL[P[j]]) for j in bad[:25]],len(bad),"first differing" ,int(bad[0]) if len(bad) else None,flush=True)
