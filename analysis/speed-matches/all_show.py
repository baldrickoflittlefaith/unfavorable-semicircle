"""Best lines of an all_search.py result. python all_show.py FILE.npz [class 2] [direction f|b|u] [how many] [ID: only this slow one]"""
import sys,os,numpy as np; W=os.environ["SPEED"]+"/"; z=np.load(sys.argv[1]); B,S,T=z["best"],z["slow"],z["targets"]; cl=int(sys.argv[2]) if len(sys.argv)>2 else 2; d="fbu".index(sys.argv[3]) if len(sys.argv)>3 else 0; n=int(sys.argv[4]) if len(sys.argv)>4 else 25; only=sys.argv[5] if len(sys.argv)>5 else None
NM={l.split("\t")[0]:l.rstrip("\n").split("\t")[4].split("/")[-1][:30] for l in open(W+"list.tsv")}; A=B[:,d,cl]; o=np.argsort(-A[...,0],axis=None); seen=set(); k=0
for i in o:
    a,b=np.unravel_index(i,A.shape[:2]); 
    if only and S[a][0]!=only: continue
    key=(NM[S[a][0]],NM[T[b][0]])
    if key in seen: continue
    seen.add(key); r=A[a,b]; print("%.3f x%.3f n%d best %.2f | %s %s from %.0f s -> %s %s %.1f s"%(r[0],r[1],r[4],r[7],NM[S[a][0]],S[a][1],r[2],NM[T[b][0]],T[b][1],r[3])); k+=1
    if k>=n: break
