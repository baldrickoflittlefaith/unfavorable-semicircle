"""1r: which piece is file 0?  A separate count in whole numbers, without the solver.  Use: python3 -B depth_zero.py CIRCLE.npy LABELS_OUT.txt > depth_zero.txt"""
import sys,csv,collections; sys.path.insert(0,"analysis/mnat-round3"); import numpy as np; from net import run,M
def cnt(f,Q): return sorted(collections.Counter(int((f[n]-f[n-55]+f[n-34])%Q) for n in range(55,len(f)) if min(f[n],f[n-55],f[n-34])>=0).items(),key=lambda x:-x[1])[:4]
for n,s,N in (("CAB",223081250,1024),("MUL",306479546,4096)):
    f=[int(v)*19//M for v in run(s,N)]; print(n,"control, known numbers:",cnt(f,19),"turned by 5:",cnt([(x+5)%19 for x in f],19))
q=np.load(sys.argv[1]).astype(int); at,v=q[:100],q[100:]; f=[int(at[x]) if x>=0 else -1 for x in v]; c=cnt(f,100); print("DEPTH, solver's numbers:",c,"triples",sum(k for _,k in c))
a={x for x,_ in c[:2]}; h=next(x for x in a if (x-1)%100 in a); g=[(x-h)%100 if x>=0 else -1 for x in f]; print("file number = place -",h,":",cnt(g,100)); o=np.argsort((at-h)%100); print("pieces of the files 0 to 99:",[int(k)+1 for k in o])
print("in the sending order, files used:",len({x for x in g if x>=0})); open(sys.argv[2],"w").write(" ".join(map(str,g)))
