"""The check of a lead.  SPEED=work python -B all_check.py LEADS.tsv OUT.tsv      LEADS: slow ID, side, fast ID, side, speed, start in the slow one s, place in the fast one s, direction (f|b)"""
from all_lib import *
NM={}; ME={}
for m in meta(): ME[m[0]]=m; NM[m[0]]=m[4].split("/")[-1][:34]
import subprocess; P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; KEEP={}
def load(k,c):
    """the video's own file, 8,000 a second (our controls: the work copy)"""
    if (k,c) in KEEP: return KEEP[k,c]
    f=ME[k][4]
    if k.startswith("ctl"): x=np.fromfile(W+"w/%s.f16"%k,"f2"); assert RATE[k]==8000
    else:
        pan={"M":"pan=mono|c0=c0","L":"pan=mono|c0=c0","R":"pan=mono|c0=c1","D":"pan=mono|c0=c0-c1"}[c]; x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f if f[0]=="/" else P+f,"-map","0:a:0","-af",pan,"-ar","8000","-f","s16le","-"],capture_output=True).stdout,"i2").astype("f4"); x/=32768; x=x.astype("f2")
    while len(KEEP)>3: KEEP.pop(next(iter(KEEP)))
    KEEP[k,c]=torch.tensor(x,device=G); return KEEP[k,c]
def F(x,q): dd=max(1,int(8000*q/8000)); E=power(decimate(x,dd),8000/dd,float(q),"fine"); return None if E is None else feat(E,"fine")
def lay(A,B,ban=None):
    """A: pieces x l x 80 on B: rows x 80. Score at every place"""
    l=A.shape[1]; n=len(B)-l+1
    if n<1: return torch.zeros(len(A),1,device=G)
    N=1<<int(np.ceil(np.log2(len(B)+l))); a=A/A.square().sum((1,2),keepdim=True).clamp(min=1e-6).sqrt(); o=[]; FB=torch.fft.rfft(B,N,dim=0)
    for i in range(0,len(a),8): o.append(torch.fft.irfft((torch.fft.rfft(a[i:i+8],N,dim=1).conj()*FB).sum(2),N,dim=1)[:,:n])
    c=torch.nn.functional.pad(B.square().sum(1).cumsum(0),(1,0)); return torch.cat(o)/(c[l:]-c[:-l]).clamp(min=.3*l*80*.5).sqrt()
def usable(A): u=A.square().sum(2); return (u.sum(1)**2/(u.square().sum(1)*A.shape[1]).clamp(min=1e-6)>=.25)&(u.sum(1)>.15*A.shape[1]*80)
def cut(X,st,l): return torch.stack([X[s:s+l] for s in st])
def line(t,p,q0,tol,fixed=False):
    """best line p=a+b*t with b within 3% of 1 (fixed: b=1): which points are on it"""
    best=(0,1.,0.,np.zeros(len(t),bool))
    for i in range(len(t)):
        for j in [i]+[j for j in range(len(t)) if j!=i]:
            if i==j: b=1.
            elif fixed: break
            else:
                b=(p[j]-p[i])/(t[j]-t[i])
                if abs(b-1)>.03: continue
            a=p[i]-b*t[i]; k=np.abs(p-a-b*t)<=tol; 
            if k.sum()>best[0]: best=(k.sum(),b,a,k)
    n,b,a,k=best
    if n>=3 and not fixed: b,a=np.polyfit(t[k],p[k],1); k=np.abs(p-a-b*t)<=tol
    return int(k.sum()),b,a,k
def places(x,B,q,st,l,back,off):
    """pieces from st s (time of the sped-up sound), l s long, on B (rows) -> place s, score, best elsewhere, score at 'line' not known here"""
    X=F(x,q); ok=[s for s in st if int(s*16)+int(l*16)<=len(X)]
    if len(ok)<3: return None
    A=cut(X,[int(s*16) for s in ok],int(l*16)); u=usable(A).cpu().numpy(); A=A.flip(1) if back else A; R=lay(A,B); v,j=R.max(1); return np.array(ok),(j/16+off).cpu().numpy(),v.cpu().numpy(),R,u
def even2(x,lo,hi):
    """8,000 a second in and out; pitches (+-5 Hz) and time (0.25 s) evened"""
    n=len(x); X=torch.fft.rfft(x-x.mean()); f0=8000/n; h=max(2,int(5/f0)); X=X/(torch.sqrt(rm(X.abs()**2,h))+1e-12); f=torch.arange(len(X),device=G)*f0; X[(f<lo)|(f>hi)]=0; z=torch.fft.irfft(X,n); return z/(torch.sqrt(rm(z*z,1000))+.1*z.std())
if __name__=="__main__":
    o=open(sys.argv[2],"a")
    for ln in open(sys.argv[1]):
        a=ln.rstrip("\n").split("\t"); ks,cs,kf,cf=a[:4]; q=float(a[4]); s0=float(a[5]); f0=float(a[6]); back=a[7]=="b"
        try:
            x=load(ks,cs); y=load(kf,cf); lf=len(y)/8000; ls=len(x)/8000
            # window in the fast one: all of it up to 10 minutes round the place; the slow one: the lead and 4 minutes (of the fast one) before and after
            w0=max(0,min(f0-300,lf-600)) if lf>600 else 0; yy=y[int(w0*8000):int((w0+600)*8000)]; B=F(yy.float().half(),1.); u0=max(0,s0-240*q); u1=min(ls,s0+(480+240)*q); xs=x[int(u0*8000):int(u1*8000)]; T=len(xs)/8000/q
            l=max(2.,min(10.,T/6)); st=np.arange(0,T-l,l); best=None
            for dq in np.arange(-6,7)*.0025:
                r=places(xs,B,q*(1+dq),st,l,back,w0)
                if r is None: continue
                t,p,v,R,u=r; p=-p-l if back else p; t,p,v=t[u],p[u],v[u]
                if len(t)<3: continue
                n,b,c,k=line(t,p,q,.35)
                if best is None or (v*k).sum()>best[0]: best=((v*k).sum(),q*(1+dq)/b,n,len(t),t[k],p[k],l)
            if best is None: o.write(ln.rstrip("\n")+"\tNO USABLE PIECES\n"); o.flush(); continue
            qf=best[1]
            # second look with the fitted speed; the stretch = from the first to the last piece of the longest run in line (gaps of up to 3)
            r=places(xs,B,qf,st,l,back,w0); t,p,v,R,u=r; pp=-p-l if back else p; n,b,c,k=line(t[u],pp[u],qf,.3); qf=qf/b; g=np.flatnonzero(u)[k]
            if n<3: o.write(ln.rstrip("\n")+"\tno line: %d of %d\n"%(n,u.sum())); o.flush(); print(NM[ks],NM[kf],"no line",flush=True); continue
            runs=np.split(g,np.flatnonzero(np.diff(g)>4)+1); g=max(runs,key=len); A0=t[g[0]]*b; A1=(t[g[-1]]+l)*b; D=A1-A0; m=int(max(4,min(24,D/2))); L=D/m; res={}
            for nm,qq,bk in (("on",qf,back),("back",qf,not back),("m3",qf*.97,back),("p3",qf*1.03,back)):
                e=qf/qq; r=places(xs,B,qq,(A0+np.arange(m)*L)*e,L*min(e,1)*.999,bk,w0)
                if r is None: res[nm]=(0,0); continue
                t,p,v,R,u=r; pp=-p-L if bk else p
                if u.sum()<3: res[nm]=(0,int(u.sum())); continue
                n2,b2,c2,k2=line(t[u],pp[u],qq,.25,nm in ('m3','p3')); res[nm]=(n2,int(u.sum()))
                if nm=="on":
                    sc=[]; 
                    for i in np.flatnonzero(u):
                        z=c2+b2*t[i]; z=-z-L if bk else z; j=int(round((z-w0)*16)); s=R[i]; lo,hi=max(0,j-6),max(1,min(len(s),j+7)); at=float(s[lo:hi].max()) if hi>lo else 0; e2=s.clone(); e2[max(0,j-16):max(0,j+17)]=-1; sc.append((at,float(e2.max())))
                    sc=np.array(sc); uni=(sc[:,0]>=1.1*sc[:,1]).mean(); med=np.median(sc[:,0]); med2=np.median(sc[:,1]); F0=c2+b2*A0; qf2=qf/b2
            qf=qf2; fs=F0; fe=(-F0-D) if back else F0+D; ss=u0+A0*qf; se=u0+A1*qf
            # wave
            W2=[]; 
            for lo,hi in ((40,950),(950,3800)):
                wb=[0,0,0.,0.]; mm=int(min(24,max(4,D/2))); wl=min(2.,D/mm); a0=int((ss-1*qf)*8000); seg=x[max(0,a0):int((se+qf)*8000)].float(); pad=max(0,-a0)/8000/qf
                fa=(F0-1) if not back else (-F0-D-1); fa=max(0,fa); yv=even2(y[int(fa*8000):int((fa+D+4)*8000)].float(),lo,hi)
                for bk in (False,True):
                    for dq in (np.arange(-15,16)*.0002 if not bk else [0.,-.001,.001]):
                        N=int(len(seg)/(qf*(1+dq)))//2*2; X=torch.fft.rfft(seg); Y=torch.zeros(N//2+1,dtype=X.dtype,device=G); q_=min(len(X),len(Y)); Y[:q_]=X[:q_]; z=even2(torch.fft.irfft(Y,N),lo,hi); z=z.flip(0) if back!=bk else z
                        n8=int(wl*8000); sp=[int((i+.25)*(len(z)-n8)/mm) for i in range(mm)]; A=torch.stack([z[s:s+n8] for s in sp]); NN=1<<int(np.ceil(np.log2(len(yv)+n8))); r=torch.fft.irfft(torch.fft.rfft(A,NN,dim=1).conj()*torch.fft.rfft(yv,NN),NN,dim=1)[:,:len(yv)-n8]; e=torch.nn.functional.pad(yv.double().square().cumsum(0),(1,0)); r=r/((e[n8:]-e[:-n8])[:r.shape[1]].clamp(min=.2*n8).sqrt().float()*A.norm(dim=1,keepdim=True)); v,j=r.abs().max(1); j=j.cpu().numpy()/8000; v=v.cpu().numpy(); n3,b3,c3,k3=line(np.array(sp)/8000,j,1,.005)
                        if n3>wb[1 if bk else 0]: 
                            wb[1 if bk else 0]=n3
                            if not bk: wb[2]=qf*(1+dq)/b3; wb[3]=float(np.median(v[k3]))
                W2.append("%d/%d back %d q %.5f like %.2f"%(wb[0],mm,wb[1],wb[2],wb[3]))
            tx="%s\tspeed %.4f\tslow %.1f-%.1f\tfast %.1f-%.1f\tline %d/%d back %d/%d -3%% %d/%d +3%% %d/%d\tsingle %.2f (%.2f against %.2f)\twave %s | %s"%(back and "BACKWARDS" or "forwards",qf,ss,se,*( (fe,fe+D) if back else (fs,fe) ),*res["on"],*res["back"],*res["m3"],*res["p3"],uni,med,med2,*W2)
            o.write(ln.rstrip("\n")+"\t"+tx+"\n"); o.flush(); print("%.0f"%(time.time()-T0),NM[ks],cs,"->",NM[kf],cf,tx.replace("\t"," ; "),flush=True)
        except Exception as e:
            import traceback; traceback.print_exc(); o.write(ln.rstrip("\n")+"\tERROR %r\n"%e); o.flush()
