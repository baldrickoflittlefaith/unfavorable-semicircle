"""1f: BRILL's dots against every start.  Use: python3 -B dots_run.py DOTSPROGRAM > dots_run.txt"""
import sys,subprocess; sys.path.insert(0,"analysis/mnat-round3"); from net import *
A,B,_=coefs(400); AB="\n".join(f"{x} {y}" for x,y in zip(A,B)); g=np.random.default_rng(2)
def go(nm,P): r=subprocess.run([sys.argv[1],"120","7"],input=f"{len(P)}\n{' '.join(map(str,P))}\n{AB}",capture_output=True,text=True); print(nm,"|",r.stdout.strip(),flush=True)
for S,s,p in ((123456,3,5),(1999999999,11,6)): u=run(S,200).astype(np.int64)*50//M; P=[int(u[s+p*j+1]*50+u[s+p*j]) for j in range(10)]; P=[P[i] for i in g.permutation(10)[:8]]; go(f"planted, start {S}, first {s}, step {p}",P)
z=np.load("analysis/brill-dots/dots.npz"); o=np.concatenate([[0],np.cumsum(z["count"].astype(int))]); n=z["num"]; full=np.flatnonzero(z["count"]==10)
for i in list(full[:4])+list(full[n[full]>21001][:3])+list(full[-3:]): q=slice(o[i],o[i+1]); k=np.argsort(-np.abs(z["bright"][q].astype(int)-int(z["back"][i]))); go(f"BRILL {n[i]}",[int(x) for x in z["place"][q][k]])
