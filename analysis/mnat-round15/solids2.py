"""FOND in FEND, with the program of test 1.   PY -B analysis/mnat-round15/solids2.py > analysis/mnat-round15/solids2.txt    (marks in CHECKS.txt, 11)"""
import sys; sys.path.insert(0,"analysis/mnat-round15"); from solids import *
S,U=load(); A=fit(U.pop("FOND"),90.); FE=U.pop("FEND"); U["POINT"]=S["POINT"]; U["DUAL"]=S["DUAL"]; U={k:v for k,v in U.items() if k not in("shell 5","shell 6","relief 5","relief 6")}
P=even(A); As=pieces(P); T={}; print("FOND: pieces of",[len(a.P) for a in As],flush=True); half=113.
for n in["FEND"]+list(U): T[n]=match(As,Shape(fit(FE if n=="FEND" else U[n],half))); print(f"  in {n:10s}"," ".join(f"{x[0]:.2f}" for x in T[n]),"| best",max(T[n][:8]),"| whole",T[n][8],flush=True)
K=[]
for i in range(10): X,z=known(P,U,i,5.,half); m=match(As[:8],Shape(X)); K.append(m); print(f"  known {i} size {z:.2f}"," ".join(f"{x[0]:.2f}" for x in m),"| best",max(m),flush=True)
mid=np.median(np.array([[x[0] for x in T[n]] for n in U]),0); lead=lambda m:max(x[0]-c for x,c in zip(m[:8],mid)); u=sorted(((round(lead(T[n]),3),n) for n in U),reverse=True); k=sorted(round(lead(m),3) for m in K)
print(f"MEASURE: in FEND {lead(T['FEND']):.3f} | unrelated, highest {u[:4]} | known cases above every unrelated {sum(x>u[0][0] for x in k)} of 10, all {k}"); w=sorted(((round(T[n][8][0],3),n) for n in U),reverse=True); print(f"WHOLE: in FEND {T['FEND'][8][0]:.3f} | unrelated {w[:4]}")
