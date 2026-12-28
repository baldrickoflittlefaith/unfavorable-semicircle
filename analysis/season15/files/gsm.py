# The three 160-sample clips as GSM 6.10: libgsm decodes a 33-byte frame only if its first half-byte is D; otherwise the old 160 samples are heard again.
# Lists which frames changed, i.e. which 33-byte steps of the source file begin with D, and compares them with genuine files.
# usage: gsm.py noise.pkl heads_folder [out.json]
import sys,glob,json,pickle,numpy as np
d=pickle.load(open(sys.argv[1],'rb'));P={}
for k in('f47ccf3f','5e1085c4','6c5ca3fd'):
    x=[v for m,v in d.items() if m.startswith(k)][0]['a'][:,0].astype('f8')
    sc=[]
    for o in range(160):
        f=x[o:o+(len(x)-o)//160*160].reshape(-1,160);g=np.sqrt(((f[1:]-f[:-1])**2).mean(1));sc.append((float((g<.05).mean()),o))
    f=x[32:32+(len(x)-32)//160*160].reshape(-1,160);g=np.sqrt(((f[1:]-f[:-1])**2).mean(1));on=np.nonzero(f.std(1)>.01)[0];last=on[-1]
    A=[int(i)+1-7 for i in np.nonzero(g[:last]>.15)[0]]      # frame 0 starts at sample 1152 = 448 samples before the first audible sample of the other clips
    n=int(last)-7+1;P[k]=(A,n);r=np.diff(A)
    print(k,'best grid offsets',[o for _,o in sorted(sc,reverse=True)[:4]],'frames',n,'=> file of about',n*33,'bytes; accepted',len(A),'= 1 in %.1f'%(n/len(A)))
    if len(r)>5:
        m=r.mean();print('   gaps mean %.1f sd %.1f (chance process: %.1f)'%(m,r.std(),np.sqrt(m*m-m)))
        run=[];s=0
        for i in range(1,len(A)+1):
            if i==len(A) or A[i]!=A[i-1]+1:
                if i-s>=4:run.append((A[s]*33,(A[i-1]+1)*33,i-s))
                s=i
        print('   runs of 4+ accepted frames in a row (from byte, to byte, frames):',run)
if len(sys.argv)>3:json.dump({k:dict(accepted_frames=a,frames=n) for k,(a,n) in P.items()},open(sys.argv[3],'w'))
fs=[f for f in sorted(glob.glob(sys.argv[2]+'/*')) if not f.endswith('.n')];nt=0;R={k:[] for k in P};low=0;tot=0
for f in fs:
    b=np.fromfile(f,'u1')
    if len(b)<20000:continue
    D=(b>>4)==13;tot+=1;m=min(len(b)//33,1037);low+=D[:m*33:33].sum()<=max(1,2*m//1037)
    for k in('f47ccf3f','5e1085c4'):
        A,n=P[k];v=np.zeros(n,bool);v[[a for a in A if a>=0]]=1
        for o in range(-66,133):
            s=max(0,-(o//33)) if o<0 else 0;q=D[o+33*s::33];w=v[s:s+len(q)];q=q[:len(w)]
            if len(q)<500 or q.sum()<8:continue
            nt+=1;c=np.corrcoef(q,w)[0,1]
            if c>.12:R[k].append((round(float(c),3),o,f[-40:][:8]))
print('comparisons',nt,'files',tot,'(a true match would be near 1.0)')
for k in('f47ccf3f','5e1085c4'):print(k,'best',sorted(R[k],reverse=True)[:4])
print('genuine files as poor in D as 6c5ca3fd: %d of %d'%(low,tot))
