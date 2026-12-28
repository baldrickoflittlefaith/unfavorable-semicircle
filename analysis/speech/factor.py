# every long file (mono mix, plus L-R if stereo) x 36 characters at exact speed factors. ROOT shard n
import sys; sys.path.insert(0,sys.argv[1]); from lib import *
sr=4000; N=1<<18; T=templates(sr); out=[]; names=[]
SP=[1/4,1/3,1/2,2/3,3/4,.8,1.25,4/3,1.5,2,3,4]; TT=[]
for v in SP:
    r=[]
    for t in T: n=int(len(t)*2/v/2)*2; F=np.fft.rfft(t,2*len(t)); G=np.zeros(n//2+1,complex); m=min(len(F),len(G)); G[:m]=F[:m]; y=np.fft.irfft(G,n)[:int(len(t)/v)]; r.append((np.fft.rfft(y,N),len(y)))
    TT.append(r)
L=[l.rstrip("\n").split("\t") for l in open(R+"/files.tsv")]; L=[l for l in L if not any(q in l[2] for q in("N_ BRILL","BROTHER","BELT","LIMIT-lWOQ1qEzM0c.webm","BRING-XmpxptOVfi4.mp4","RESET"))]
step=N-3*sr; J=[(o,int(ch),st) for o,ch,p in L for st in range(0,os.path.getsize(o)//2//int(ch),step)][int(sys.argv[2])::int(sys.argv[3])]
for o,ch,st in J:
    x=np.memmap(o,np.int16,"r"); x=x[:len(x)//ch*ch].reshape(-1,ch); v=np.array(x[st:st+N],float)
    if len(v)<sr: continue
    for c in range(ch):
        a=v.mean(1) if c==0 else v[:,0]-v[:,1]
        if a.std()<.5: continue
        for s,r in zip(SP,TT):
            C=Chunk(a,N,sr,(90*s,min(1700*s,1950)),1,min(step,len(v)))
            for k,(F,n) in enumerate(r): q=C.ncc(F,n); i=int(q.argmax()); out.append((hash_ if False else 0,c,(st+i)/sr,s,k,q[i])); names.append(os.path.basename(o)[:28])
np.savez(R+f"/factor_{sys.argv[2]}.npz",a=np.array(out),n=np.array(names)); print("factor",sys.argv[2],len(out))
