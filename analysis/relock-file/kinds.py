"""Which kinds of held files have rows like the sound's? python -I -B kinds.py CORPUS LIST(start,size,name) BYTES_A_STEP:LEFT,RIGHT OUT"""
import sys,os,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); A=sys.argv
from fingerprint import rows,sound,K
import fingerprint; fingerprint.K=32
def label(r):
    """r: windows x 32"""
    o=np.zeros(len(r),int)
    for k in range(3,32):
        c=r[:,k-1]; ok=(c>.35)&(c>r[:,k-2]+.1)&(c>r[:,k]+.1)&(o==0); o[ok]=k
    return o
def runs(l):
    s=[]; 
    for v in l:
        if s and s[-1][0]==v: s[-1][1]+=1
        else: s.append([int(v),1])
    return s
if __name__=="__main__":
    if A[1]=="sound":
        S=sound(); 
        for c in (0,1): print("LR"[c]," ".join("%d:%d"%(v,n) if n>1 else str(v) for v,n in runs(label(S[:,32*c:32*c+32]))))
        sys.exit()
    D=np.memmap(A[1]+".bin","u1","r"); st=int(A[3].split(":")[0]); co=list(map(int,A[3].split(":")[1].split(","))); out=open(A[4],"w")
    for l in open(A[2]):
        q=l.rstrip("\n").split("\t"); a,z=int(q[0]),int(q[1]); n=min(z//st//3050,3000)
        if n<10: continue
        d=D[a:a+n*3050*st].reshape(n,3050,st)[:,:2773][:,:,co].astype("f4"); d=d-128 if st!=4 else (d+128)%256-128; L=[label(rows(d[:,:,c])[0]) for c in (0,1)]; c=[np.bincount(x,minlength=33) for x in L]; b=np.minimum(c[0],c[1]); out.write("%s\t%d\t%s\n"%(q[-1],n," ".join("%d:%d"%(k,b[k]) for k in range(3,33) if b[k]>0)))
