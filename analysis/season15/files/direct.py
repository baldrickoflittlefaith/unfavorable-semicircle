# byte-for-byte comparison of the five unidentified Blueprints with genuine files (first 90 KB of each), at file offsets 0..599, 4000 bytes at a time
# (the start of the clips is missing 448 samples, see README). usage: direct.py noise.pkl heads_folder genuine-files.tsv
import sys,os,glob,csv,numpy as np
A=os.path.dirname(os.path.abspath(__file__))+'/../ue4';sys.path.insert(0,A);a=sys.argv;sys.argv=['x',a[1]];import clips as C;D=C.load()
sz={r[0]:(int(r[1]),r[2]) for r in csv.reader(open(a[3]),delimiter='\t') if r[1].isdigit()}
W=4000;F=1<<13;q={}
for k,(e,ch) in C.CL.items():
    if k not in('8f9439bb','d66ea459','fa8ce465','d23dbbbe','ff765913'):continue
    x=D[k];n=W//2 if e=='s16' else W;x=x[:n]-x[:n].mean();q[k]=(e,np.conj(np.fft.rfft(x/np.sqrt((x*x).sum()),F)),n)
R={k:[] for k in q};nt=0
for f in sorted(glob.glob(a[2]+'/*')):
    if f.endswith('.n'):continue
    b=np.fromfile(f,'u1',count=W+600);
    if len(b)<W+600:continue
    for k,(e,Q,n) in q.items():
        best=(-1,0)
        for par in((0,1) if e=='s16' else (0,)):
            if e=='s16':
                c=b[par:];c=c[:len(c)//2*2];v=(c[0::2].astype(int)+256*c[1::2].astype(int));v=((v+32768)%65536-32768)/32768.
            else:v=C.TAB[e][b]
            m=len(v)-n;y=np.fft.irfft(np.fft.rfft(v,F)*Q,F)[:m];cs=np.r_[0,np.cumsum(v)];c2=np.r_[0,np.cumsum(v*v)]
            s=np.sqrt(np.maximum(c2[n:n+m]-c2[:m]-(cs[n:n+m]-cs[:m])**2/n,1e-6));r=y/s;i=int(r.argmax());nt+=m
            if r[i]>best[0]:best=(float(r[i]),i*(2 if e=='s16' else 1)+par)
        R[k].append(best+(os.path.basename(f),))
SZ=dict(d66ea459=97959,fa8ce465=260541,ff765913=73172,d23dbbbe=152970)
print('file/offset comparisons',nt,'genuine files',len(R['d66ea459']))
for k in R:
    R[k].sort(reverse=True);v=np.array([r[0] for r in R[k]]);S0={r[2]:r for r in R[k]};print(k,'best r',[round(r[0],3) for r in R[k][:5]],'median %.3f'%np.median(v),'| best file:',R[k][0][2][:12],sz.get(R[k][0][2],('',''))[0],'offset',R[k][0][1])
    if k in SZ:print('    files within 8 bytes of the expected size %d:'%SZ[k],sum(abs(s-SZ[k])<=8 for s,_ in sz.values()))
    if k in SZ:
        for b,(s,_) in sz.items():
            if abs(s-SZ[k])<=8:print('    that file:',b[:12],s,'bytes; r and offset',S0.get(b,'not tested')[:2])
