"""Step 4. Speech detector (silero-vad, ONNX, processor) and the known voice on the restored sounds. python -B speech.py SILERO.onnx"""
from lib import *; import onnxruntime as ort, collections
o=ort.SessionOptions(); o.intra_op_num_threads=1; o.inter_op_num_threads=1; o.enable_cpu_mem_arena=False; ss=ort.InferenceSession(sys.argv[1],o,providers=["CPUExecutionProvider"])
SP=(.25,.5,1/1.5,1.,1.5,2.,4.,8.); WL=160000
def vad(Y):
    "Y: rows of 10 s at 16 kHz; level as in voice-hunt/vlib.py. Share of frames over .5, mean"
    Y=np.tanh(Y/(np.sqrt((Y**2).mean(1,keepdims=True))+1e-7)*.08).astype(np.float32); st=np.zeros((2,len(Y),128),np.float32); cx=np.zeros((len(Y),64),np.float32); P=[]
    for i in range(0,WL-511,512): f=np.concatenate([cx,Y[:,i:i+512]],1); p,st=ss.run(None,{"input":f,"state":st,"sr":np.array(16000,np.int64)}); P.append(p[:,0]); cx=f[:,-64:]
    P=np.array(P); return (P>.5).mean(0),P.mean(0)
def fast(x,sp,fs=FS):
    "x played sp times faster, at 16 kHz"
    n=int(len(x)/fs/sp*16000); N,M,_=lengths(len(x),16000/(fs*sp)); X=sf.rfft(x-x.mean(),N); G=np.zeros(M//2+1,np.complex64); K=min(len(X),len(G)); G[:K]=X[:K]; f=np.arange(len(G))*16000/M; G*=(1/(1+np.exp(-(f-60)/8))).astype(np.float32); y=sf.irfft(G,M)[:n]; return y/(y.std()+1e-9)
def windows(y): n=max(1,int(np.ceil((len(y)-.15*WL)/WL))); return np.pad(y,(0,max(0,n*WL-len(y))))[:n*WL].reshape(n,WL)
def main():
    B=collections.defaultdict(list); info={}
    for kind in ("restored","posted"):
        for sp in SP:
            for back in (0,1):
                r=[]
                for k in BRO:
                    X=np.load(W/f"rest-{k}.npy") if kind=="restored" else low(k)
                    for c in (0,1):
                        y=windows(fast(X[c][::-1] if back else X[c],sp))
                        for a in range(0,len(y),32): s,m=vad(y[a:a+32]); r+=[(float(q),float(z),k,"LR"[c],(a+j)*10*sp) for j,(q,z) in enumerate(zip(s,m))]
                B[kind,sp,back]=r
            f,b=B[kind,sp,0],B[kind,sp,1]; h=max(b)[0]; lead=sorted([q for q in f if q[0]>h],reverse=True); print("%-8s speed %.2f: %4d windows; share of frames over .5: highest forwards %.2f (%s %s %.0f s), backwards %.2f; middle %.3f, %.3f; windows over .5: %d, %d; leads %d %s"%(kind,sp,len(f),max(f)[0],*max(f)[2:],h,np.median([q[0] for q in f]),np.median([q[0] for q in b]),sum(q[0]>.5 for q in f),sum(q[0]>.5 for q in b),len(lead)," ".join("%s%s@%.0f:%.2f"%(q[2],q[3],q[4],q[0]) for q in lead[:6])),flush=True)
    text="This is a test made for the study. The quick brown fox jumps over the lazy dog, and nobody in the old house heard it pass the window before morning."
    w=subprocess.run(["espeak-ng","-v","en","-s","150","--stdout",text],capture_output=True).stdout; import io; from scipy.io import wavfile; sr,v=wavfile.read(io.BytesIO(w)); v=resample_poly(v.astype(np.float32),16000,sr); v=v[:WL]; v=np.pad(v,(0,WL-len(v))); print("our speech alone: share %.2f; cut at 2,300 Hz %.2f"%(vad(v[None])[0][0],vad(shape(v,lambda f:(f<2300)*1.,16000)[None])[0][0])); rng=np.random.default_rng(2); f0,g0=gain()
    for sp in SP:
        h=max(B["restored",sp,1])[0]; o=[]
        for lev in (6,0,-6):
            s=[]
            for q in range(12):
                k=EIGHT[q%8]; c=q//8; x=low(k)[c]; n=int(10*sp*FS); a=rng.integers(0,len(x)-n); N,M,_=lengths(WL,FS*sp/16000); V=sf.rfft(v,N); G=np.zeros(M//2+1,np.complex64); K=min(len(V),len(G)); G[:K]=V[:K]; u=sf.irfft(G,M)[:n]; u=np.pad(u,(0,n-len(u))); u=shape(u,lambda z:np.interp(z,f0,g0)*(z<2300)); y=x[a:a+n]; y=y+u*(y.std()+1e-4)/u.std()*10**(lev/20)
                s.append(float(vad(windows(fast(restore(y),sp))[:1])[0][0]))
            o.append("%+d dB: %d of 12 (middle share %.2f)"%(lev,sum(z>h for z in s),np.median(s)))
        print("OUR speech, speed %.2f, found above %.2f:"%(sp,h),"; ".join(o),flush=True)
    # the known voice
    import json; t=np.load(P/"analysis/voice-hunt/inputs/voice-reading-16k.npy").astype(np.float32); sg_=json.load(open(P/"viewer/review/segments.json")); T=[]; FV=4000
    for s in sg_: a=max(0,int((s["start"]-.03)*16000)); b=int((s["start"]+max(s["length"],.3)+.05)*16000); T.append(t[a:b])
    from sample import lay
    for sp in SP:
        r=[]; bk=[]; top=min(1700,2300*sp)
        for k in BRO:
            X=np.load(W/f"rest-{k}.npy")
            for c in (0,1):
                y=shape(resample_poly(fast(X[c],sp),1,4),lambda f:((f>90)&(f<top))*1.,FV)
                N=sf.next_fast_len(len(y)+8000,real=True); Y=sf.rfft(y,N); q=np.cumsum(np.r_[0,y.astype(float)**2])
                for i,z in enumerate(T):
                    z=shape(resample_poly(z,1,4),lambda f:((f>90)&(f<top))*1.,FV); n=len(z); z=z/np.sqrt(z@z); e=np.maximum(q[n:]-q[:-n],1e-3*n); 
                    for l,zz in ((r,z),(bk,z[::-1])): m=sf.irfft(Y*sf.rfft(zz,N).conj(),N)[:len(e)]/np.sqrt(e); j=int(m.argmax()); l.append((float(m[j]),i,k,"LR"[c],round(j/FV*sp,1)))
        print("known voice, speed %.2f: highest %.2f (clip %d, %s %s %.1f s); backwards %.2f"%(sp,*max(r),max(bk)[0]),flush=True)
if __name__=="__main__": main()
