"""1b: follow every find along its distance. python runs.py WORK OUT.tsv > runs.txt   (after pairs.py 0 and 1)
Whole soundtrack at 1 kHz, 60-450 Hz, evened out in 8 s stretches that overlap by half. For every distance found: score in 0.5 s windows, best of 11 shifts (5 ms either way), from 100 s before to 100 s after each find,
further if a run reaches the edge. Luck: the same windows 7.3 s out of step (threshold) and the whole search 11.3 s out of step (runs found by luck)."""
import sys,os,numpy as np; from scipy.ndimage import uniform_filter1d
W=sys.argv[1]; x=np.fromfile(W+"/h1.f32",np.float32); n=8000; h=4000; w=np.hanning(n+1)[:n].astype(np.float32); f=np.fft.rfftfreq(n,1e-3)
if not os.path.exists(W+"/white.npy"):
    Y=np.zeros(len(x),np.float32)
    for i in range(0,len(x)-n+1,h):
        s=x[i:i+n]
        if s.std()<100: continue
        S=np.fft.rfft((s-s.mean())*np.sqrt(w)); P=uniform_filter1d(abs(S)**2,33); S/=np.sqrt(P+1e-3); S[(f<60)|(f>450)]=0; Y[i:i+n]+=np.fft.irfft(S,n)*np.sqrt(w)
    Y/=Y[:10**7].std(); np.save(W+"/white.npy",Y)
Y=np.load(W+"/white.npy"); M=500; N=len(Y)//M; cs=np.r_[0,np.cumsum(Y.astype(np.float64)**2)]
p=np.concatenate([np.load(W+"/pairs%d.npy"%q) for q in (0,1)]); a,b=p[:,0].astype(int),p[:,1].astype(int); Bk=np.zeros(5000); np.maximum.at(Bk,a,p[:,4]); np.maximum.at(Bk,b,p[:,4]); mark=1.3*np.maximum(.06,np.maximum(Bk[a],Bk[b]))
print("pairs of blocks kept %d; highest backwards score in all %.3f, usual highest for one block %.3f"%(len(p),p[:,4].max(),np.median(Bk[Bk>0])))
print("pairs 1.3 times over both blocks' own highest: forwards %d, backwards 0 by definition; pairs over the highest backwards score of all: %d"%((p[:,3]>mark).sum(),(p[:,3]>p[:,4].max()).sum()))
g=p[p[:,3]>mark]; D={}
for r in g[np.argsort(-g[:,3])]:
    k=round(r[2]/.02); q=next((D[k+e] for e in (0,-1,1) if k+e in D),None)
    if q is None: D[k]=q=[r[2],set()]
    q[1].add(int(r[0]))
print("different distances:",len(D))
def score(d,i0,i1):
    i=np.arange(i0,i1)*M; L=int(round(d*1000)); A=Y[i0*M:i1*M].reshape(-1,M); ea=cs[i+M]-cs[i]; out=np.zeros((11,i1-i0),np.float32)
    for q in range(11): s=L+q-5; eb=cs[i+s+M]-cs[i+s]; out[q]=(A*Y[i0*M+s:i1*M+s].reshape(-1,M)).sum(1)/np.sqrt((ea+25)*(eb+25))
    k=abs(out).argmax(0); return out[k,np.arange(i1-i0)],k-5
def regions(B,d,pad=200):
    top=N-int(d*2)-3; o=[]
    for lo,hi in sorted((max(0,16*c-pad),min(top,16*c+16+pad)) for c in B):
        if hi-lo<40: continue
        if o and lo<=o[-1][1]: o[-1][1]=max(hi,o[-1][1])
        else: o.append([lo,hi])
    return o
def follow(d,lo,hi,th):
    R=[]; top=N-int(d*2)-3
    while True:
        v,k=score(d,lo,hi); ok=abs(v)>th; e0,e1=ok[:4].any() and lo>0,ok[-4:].any() and hi<top
        if not(e0 or e1): break
        lo=max(0,lo-400*e0); hi=min(top,hi+400*e1)
        if hi-lo>30000: break
    i=0; m=len(v)
    while i<m:
        if not ok[i]: i+=1; continue
        j=i
        while ok[j+1:j+4].any(): j+=1+int(np.argmax(ok[j+1:j+4]))
        u=np.arange(i,j+1)[ok[i:j+1]]; md=float(np.median(abs(v[i:j+1])))
        if j-i+1>=6 and len(u)>=.6*(j-i+1) and md>th*1.1:
            z=k[u]; c=np.median(z)
            if (abs(z-c)<=2).mean()>=.7: R.append(((lo+i)*.5,(lo+j+1)*.5,d+c/1000,md,int(np.sign(np.median(v[i:j+1]))),float(np.ptp(np.quantile(z,(.1,.9)))),th))
        i=j+1
    return R
R=[]; Z=[]
for d,B in D.values():
    if d<1: continue
    rg=regions(B,d)
    if not rg: continue
    th=max(.15,np.quantile(np.concatenate([abs(score(d+7.3 if d+7.3<34900 else d-7.3,lo,min(hi,N-int(d*2)-20))[0]) for lo,hi in rg if min(hi,N-int(d*2)-20)>lo] or [np.array([1.])]),.99))
    for lo,hi in rg:
        R+=follow(d,lo,hi,th)
        if hi<N-int(d*2)-60: Z+=follow(d+11.3,lo,hi,th)
print("LUCK: the same distances 11.3 s out of step give %d runs, longest %.1f s; the real ones %d"%(len(Z),max([r[1]-r[0] for r in Z],default=0),len(R)))
R.sort(key=lambda r:-(r[1]-r[0])); keep=[]
for r in R:
    if not any(abs(r[2]-q[2])<.015 and min(r[1],q[1])-max(r[0],q[0])>0 for q in keep): keep.append(r)
keep.sort(); print("runs:",len(keep),"; total length %.0f s"%sum(r[1]-r[0] for r in keep))
cov=np.zeros(70002,bool)
for r in keep: cov[int(r[0]*2):int(r[1]*2)]=1; cov[int((r[0]+r[2])*2):int((r[1]+r[2])*2)]=1
e=np.array([x[i*M:i*M+M].std() for i in range(N)]); L=e>.02*np.median(e); print("sounding %.0f s; %.0f s of it (%.1f%%) has at least one copy elsewhere"%(L.sum()/2,(cov[:N]&L).sum()/2,100*(cov[:N]&L).sum()/L.sum()))
with open(sys.argv[2],"w") as o:
    o.write("start\tend\tcopy_start\tcopy_end\tdistance\tlength\tmiddle_score\tsign\twander_ms\tluck99\n"); [o.write("%.1f\t%.1f\t%.1f\t%.1f\t%.3f\t%.1f\t%.2f\t%d\t%.0f\t%.2f\n"%(r[0],r[1],r[0]+r[2],r[1]+r[2],r[2],r[1]-r[0],r[3],r[4],r[5],r[6])) for r in keep]
