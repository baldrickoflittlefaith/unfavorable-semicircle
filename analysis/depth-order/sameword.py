"""Same word? checks W1 to W6. VENV/python -I sameword.py EDGES FOLD EVENTS BUCKEYEDIR VOICE.npy SEGMENTS.json OUT.npz [VOICEHUNT: second run, everything through its denoise()]"""
import sys,io,zipfile,wave,json,re,numpy as np
from scipy.signal import resample_poly
from scipy.cluster.hierarchy import linkage,fcluster
from scipy.spatial.distance import squareform
SR=16000;e=np.geomspace(80,3000,25)*1024/SR;w=np.hanning(480);fq=np.fft.rfftfreq(1024,1/SR)
def power(a):return np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(a,480)[::160]*w,1024))**2
def bands(P):return np.stack([P[:,int(e[i]):max(int(e[i+1]),int(e[i])+1)].mean(1) for i in range(24)],1)
def feat(a,noise):
    B=np.maximum(bands(power(a))-noise,1e-12);L=10*np.log10(B);L=np.maximum(L,L.max()-30);return L-L.mean()
def pitch(a):
    o=[];rw=np.fft.irfft(np.abs(np.fft.rfft(w,1024))**2)
    for q in np.lib.stride_tricks.sliding_window_view(a,480)[::160]:
        r=np.fft.irfft(np.abs(np.fft.rfft((q-q.mean())*w,1024))**2*(fq<1000));r=r/(r[0]+1e-12)/(rw/rw[0]);i=53+int(r[53:229].argmax());o.append(12*np.log2(SR/i) if r[i]>.5 else np.nan)
    o=np.array(o);return o-np.nanmedian(o) if np.isfinite(o).sum()>4 else o*np.nan
def dtw(a,b,pa,pb):
    d=np.sqrt(((a[:,None]-b[None])**2).mean(2));n,m=d.shape;D=np.full((n+1,m+1),1e18);D[0,0]=0
    for i in range(n):
        r=D[i+1];u=np.minimum(D[i,:-1]+2*d[i],D[i,1:]+d[i])
        for j in range(m):r[j+1]=min(u[j],r[j]+d[i,j])
    i,j=n,m;p=[]
    while i and j:
        p.append((i-1,j-1));k=np.argmin((D[i-1,j-1]+2*d[i-1,j-1],D[i-1,j]+d[i-1,j-1],D[i,j-1]+d[i-1,j-1]));i,j=(i-1,j-1) if k==0 else (i-1,j) if k==1 else (i,j-1)
    p=np.array(p);q=np.abs(pa[p[:,0]]-pb[p[:,1]]);return D[n,m]/(n+m),np.nanmean(q) if np.isfinite(q).sum()>=5 else np.nan
def table(X):
    n=len(X);M=np.zeros((n,n));Q=np.full((n,n),np.nan)
    for i in range(n):
        for j in range(i):M[i,j],Q[i,j]=dtw(X[i][0],X[j][0],X[i][1],X[j][1]);M[j,i]=M[i,j];Q[j,i]=Q[i,j]
    return M,Q
def verdict(M,t):
    n=len(M);iu=np.tril_indices(n,-1);s=(M[iu]<t).mean();c=np.sort(np.bincount(fcluster(linkage(squareform(M,checks=False),"average"),t,"distance")))[::-1];c=c[c>0];k=int(np.searchsorted(np.cumsum(c),.8*n))+1
    return s,k,c,"one" if s>=.75 else "few" if 2<=k<=8 else "many" if k>8 else "one group, loose"
def auc(s,d):r=np.argsort(np.argsort(np.r_[s,d]));return 1-(r[:len(s)].sum()-len(s)*(len(s)-1)/2)/(len(s)*len(d))
DN=len(sys.argv)>8
if DN:
    sys.path.insert(0,sys.argv[8]);import vlib
    def dn(x,c=18*SR):return np.concatenate([vlib.denoise(vlib.torch.from_numpy(np.ascontiguousarray(x[a:a+c],np.float32))[None].to("cuda"))[0].cpu().numpy() for a in range(0,len(x),c) if len(x)-a>1024])
S_,D_,SP,DP,BK=[],[],[],[],{}
for sp in ("s03","s06","s10","s11"):
    tok={};z=zipfile.ZipFile(f"{sys.argv[4]}/{sp}.zip")
    for n in sorted(z.namelist()):
        if not n.endswith(".zip"):continue
        y=zipfile.ZipFile(io.BytesIO(z.read(n)));wv=wave.open(io.BytesIO(y.read([q for q in y.namelist() if q.endswith(".wav")][0])));sr=wv.getframerate();x=np.frombuffer(wv.readframes(wv.getnframes()),np.int16).astype(np.float32)/32768
        if sr!=SR:x=resample_poly(x,SR,sr)
        if DN:x=dn(x)
        P=bands(power(x[:SR*120]));noise=np.percentile(P,10,axis=0)*(not DN);t0=0;body=y.read([q for q in y.namelist() if q.endswith(".words")][0]).decode("latin1").split("#\n",1)[-1]
        for l in body.splitlines():
            g=re.match(r"\s*([\d.]+)\s+\d+\s+([^;]+);",l)
            if not g:continue
            t1=float(g[1]);wd=g[2].strip().lower()
            if re.fullmatch(r"[a-z']+",wd) and .35<=t1-t0<=1.3:tok.setdefault(wd,[]).append((x[int(t0*SR):int(t1*SR)+320],noise))
            t0=t1
    tok={k:v[:12] for k,v in tok.items() if len(v)>=4};tok=dict(sorted(tok.items(),key=lambda q:-len(q[1]))[:14]);lab=[];X=[]
    for k,v in tok.items():
        for a,noise in v:lab.append(k);X.append((feat(a,noise),pitch(a)))
    lab=np.array(lab);M,Q=table(X);iu=np.tril_indices(len(X),-1);same=(lab[:,None]==lab[None])[iu];S_+=M[iu][same].tolist();D_+=M[iu][~same].tolist();SP+=Q[iu][same].tolist();DP+=Q[iu][~same].tolist();BK[sp]=(lab,M)
    print(sp,"words",{k:len(v) for k,v in tok.items()},"| area under curve %.2f"%auc(M[iu][same],M[iu][~same]),flush=True)
S_,D_=map(np.array,(S_,D_));g=np.sort(np.r_[S_,D_])[::20];t=g[np.argmin([abs((S_>v).mean()-(D_<v).mean()) for v in g])];A=auc(S_,D_)
print("YARDSTICK same-word pairs",len(S_),"median %.2f"%np.median(S_),"| different-word",len(D_),"median %.2f"%np.median(D_),"| area %.3f"%A,"| limit t %.2f, error %.0f%%"%(t,100*(D_<t).mean()),"| pitch-contour gap, same %.1f different %.1f semitones"%(np.nanmedian(SP),np.nanmedian(DP)))
ok=[];
for sp,(lab,M) in BK.items():
    one=[verdict(M[np.ix_(lab==k,lab==k)],t) for k in np.unique(lab)];al=verdict(M,t);ok+=[v[3]=="one" for v in one];print(sp,"each single word called 'one':",sum(v[3]=="one" for v in one),"of",len(one),"| all",len(np.unique(lab)),"words together: share under t %.2f, groups for 80%% %d, called"%al[:2],al[3])
v=np.load(sys.argv[5]).astype(np.float32);v=dn(v) if DN else v;nz=np.percentile(bands(power(v)),10,axis=0)*(not DN);C=[v[int((q["start"]-.02)*SR):int((q["start"]+q["length"]+.05)*SR)] for q in json.load(open(sys.argv[6]))];M,Q=table([(feat(a,nz),pitch(a)) for a in C]);iu=np.tril_indices(36,-1);r=verdict(M,t);print("the voice's 36 characters: median pair %.2f, share under t %.2f, groups for 80%% %d, called"%(np.median(M[iu]),r[0],r[1]),r[3])
m=np.load(sys.argv[1])["med"].astype(np.float64);S=np.load(sys.argv[2])["S0"].copy();S[35]-=798;ev=np.load(sys.argv[3])["ev"];X=[];who=[];raw=[];AA=[resample_poly(m[j][S[j]:S[j]+99328],160,441)/32768 for j in range(100)]
if DN:
    for q in range(0,100,8):
        c=dn(np.concatenate(AA[q:q+8]));l=len(AA[0]);c=np.pad(c,(0,max(0,l*len(AA[q:q+8])-len(c))));AA[q:q+8]=[c[i*l:(i+1)*l] for i in range(len(AA[q:q+8]))]
for j in range(100):
    a=AA[j];E=[tuple(map(float,p.split("-"))) for p in ev[j].split(",")];k=np.ones(len(a),bool)
    for p,q in E:k[int(max(0,p-.05)*SR):int((q+.05)*SR)]=False
    B=bands(power(a));f=np.array([k[i*160:i*160+480].all() for i in range(len(B))]);noise=np.median(B[f],0)*(not DN)
    for p,q in E:
        if p>.03 and q<2.22 and .35<=q-p<=1.3:s=a[int(p*SR):int(q*SR)+320];X.append((feat(s,noise),pitch(s)));who.append((j+1,p,q));raw.append(s)
M,Q=table(X);iu=np.tril_indices(len(X),-1);r=verdict(M,t);d=M[iu]
print("DEPTH whole events",len(X),"from",len({a for a,_,_ in who}),"sounds | pair distance 10/50/90%%: %.2f %.2f %.2f"%tuple(np.percentile(d,[10,50,90])),"| share under t %.2f | groups for 80%%: %d, sizes"%r[:2],r[2][:10].tolist(),"| CALLED",r[3],"| pitch-contour gap %.1f semitones"%np.nanmedian(Q[iu]))
print("typical DEPTH pair is closer than %.0f%% of Buckeye different-word pairs and %.0f%% of its same-word pairs"%(100*(D_>np.median(d)).mean(),100*(S_>np.median(d)).mean()))
F=1<<16;fr=np.fft.rfftfreq(F,1/SR);H=[np.fft.rfft(a,F)*((fr>80)&(fr<3000)) for a in raw];nn=[np.sqrt((np.fft.irfft(h)**2).sum()) for h in H];c=np.array([np.fft.irfft(H[i]*np.conj(H[j])).max()/nn[i]/nn[j] for i,j in zip(*iu)]);print("W5 whole-event waveform match 50/90/99%%/best: %.2f %.2f %.2f %.2f"%(*np.percentile(c,[50,90,99]),c.max()),"| pairs at 0.9 or more:",int((c>=.9).sum()),"of",len(c))
u=table([(feat(a,nz),pitch(a)) for a in C])[0][np.tril_indices(36,-1)];print("typical DEPTH pair is closer than %.0f%% of the pairs of the voice's different characters"%(100*(u>np.median(d)).mean()))
np.savez(sys.argv[7],M=M,Q=Q,who=np.array(who),t=t,wave=c)
