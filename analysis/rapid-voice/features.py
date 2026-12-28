"""Step 4: the measures of a damaged sound, by windows of 12 s.  PY -B analysis/rapid-voice/features.py WORK DIR WAY OUT   (WAY: number in undo.WAYS; DIR: folder of the damaged pieces)"""
import sys,os,numpy as np; from scipy.signal import stft,butter,sosfiltfilt,resample_poly,decimate; from scipy.fft import dct; sys.path.insert(0,"analysis/rapid-voice"); import undo as U
SR=44100; FS=11025; HOP=110
NAMES=["beat 2-8 a second, all bands","beat 2-8, bands apart","beat below 2","fastness of the beat","neighbour bands together","far bands together","voiced share","glide share","steady share","pitch spread","pitch jumps","length of voiced runs","low and upper pitch agree","voiced to unvoiced a second","loudness voiced less unvoiced","zero jumps: change","zero jumps: 2-8 a second","steadiness of the beat","beat place","strongest band: movement","strongest band: 2-8 a second"]+[f"shape {i} change" for i in range(1,9)]+[f"shape {i} speed" for i in range(1,9)]+["loudness: change","loudness: skew"]
def acf(X,lo,hi):
    """frames X -> likeness with itself at each delay lo..hi, corrected for the window"""
    n=X.shape[1]; w=np.hanning(n); m=2**int(np.ceil(np.log2(2*n))); A=np.fft.irfft(np.abs(np.fft.rfft((X-X.mean(1,keepdims=True))*w,m))**2,m)[:,:hi+1]; v=np.fft.irfft(np.abs(np.fft.rfft(w,m))**2,m)[:hi+1]; return (A/(A[:,:1]+1e-12)/(v/v[0]))[:,lo:hi+1]
def frames(x,n,hop): return np.lib.stride_tricks.sliding_window_view(x,n)[::hop]
def modul(e,fr=FS/HOP):
    """share of the change of a curve at 2 to 8 a second, below 2, and the middle rate"""
    e=(e-e.mean(-1,keepdims=True))*np.hanning(e.shape[-1]); P=np.abs(np.fft.rfft(e))**2; q=np.fft.rfftfreq(e.shape[-1],1/fr); k=(q>.25)&(q<20); t=P[...,k].sum(-1)+1e-12; return P[...,(q>=2)&(q<=8)].sum(-1)/t,P[...,(q>.25)&(q<2)].sum(-1)/t,(P[...,k]*np.log(q[k])).sum(-1)/t
def track(x,lo=60,hi=300,n=661):
    A=acf(frames(np.pad(x,n//2),n,HOP),FS//hi,FS//lo); A=A-.0008*np.arange(A.shape[1]); k=A.argmax(1); return FS/(k+FS//hi),A.max(1)
def window(x):
    """x: 12 s at 11,025"""
    n=512; Z=np.abs(stft(x,FS,nperseg=n,noverlap=n-HOP)[2])**2; q=np.fft.rfftfreq(n,1/FS); ed=np.geomspace(200,4500,19); B=np.log(np.array([Z[(q>=a)&(q<max(b,a+22))].mean(0) for a,b in zip(ed,ed[1:])])+1e-9); B=np.array([np.convolve(b,np.ones(3)/3,"same") for b in B]); out=[]
    L=np.log(np.exp(B).sum(0)); m=modul(L); mb=modul(B); out+=[m[0],mb[0].mean(),m[1],m[2]]; C=np.corrcoef(B); out+=[np.diag(C,1).mean(),np.mean([C[i,j] for i in range(18) for j in range(i+7,18)])]
    s1=butter(4,(75,1000),"band",fs=FS,output="sos"); f0,v=track(sosfiltfilt(s1,x)); lowf,lv=track(sosfiltfilt(butter(4,(75,330),"band",fs=FS,output="sos"),x)); up=np.abs(sosfiltfilt(butter(4,(350,3000),"band",fs=FS,output="sos"),x)); upf,uv=track(sosfiltfilt(butter(2,(60,900),"band",fs=FS,output="sos"),up))
    l=np.log2(f0); d=np.zeros(len(l)); d[2:-2]=(l[4:]-l[:-4]); smooth=np.abs(l-np.array([np.median(l[max(0,i-3):i+4]) for i in range(len(l))]))<.08; vo=(v>.35)&smooth; vo=np.convolve(vo,np.ones(5),"same")>=3; rate=np.abs(d)/(4*HOP/FS); g=vo&(rate>.3)&(rate<4); st=vo&(rate<=.3); ch=np.abs(np.diff(vo.astype(int))).sum(); runs=np.diff(np.flatnonzero(np.diff(np.r_[0,vo,0])!=0))[::2] if vo.any() else np.zeros(1)
    out+=[vo.mean(),g.sum()/max(vo.sum(),1),st.sum()/max(vo.sum(),1),l[vo].std() if vo.sum()>9 else 0,np.mean(np.abs(np.diff(l))[vo[1:]]>.1) if vo.any() else 0,np.log(np.mean(runs)+1)]
    both=(lv>.35)&(uv>.12); out+=[np.mean(np.abs(np.log2(lowf/upf))[both]<.1) if both.sum()>9 else 0,ch/12,(L[:len(vo)][vo[:len(L)]].mean() if vo.any() else 0)-(L[:len(vo)][~vo[:len(L)]].mean() if (~vo).any() else 0)]
    h=sosfiltfilt(butter(4,(300,4000),"band",fs=FS,output="sos"),x); zc=np.abs(np.diff(np.sign(h)))>0; z=np.log(np.convolve(zc,np.ones(330),"same")[::HOP]+3); out+=[z.std(),modul(z)[0]]
    e=L-np.convolve(L,np.ones(200)/200,"same"); a=np.correlate(e,e,"full")[len(e)-1:]; a=a/a[0]*len(e)/np.maximum(len(e)-np.arange(len(e)),1); r=a[25:160]; out+=[r.max(),np.log(25+r.argmax())]
    p=np.exp(B-B.max(0)); cen=(p**2*np.arange(18)[:,None]).sum(0)/(p**2).sum(0); out+=[cen.std(),modul(cen)[0]]; M=dct(B,axis=0,norm="ortho")[1:9]; out+=list(M.std(1))+list((M[:,6:]-M[:,:-6]).std(1)/M.std(1)); out+=[L.std(),((L-L.mean())**3).mean()/L.std()**3]; return np.array(out,float)
def piece(x,way):
    y=list(U.WAYS.values())[way](x); y=resample_poly(y,1,4); y=y/y.std(); return np.array([window(y[i*12*FS:(i+1)*12*FS]) for i in range(len(y)//(12*FS))])
if __name__=="__main__":
    W,Dn,way,out=sys.argv[1:5]; names=[l.split("\t")[0] for l in open(W+"/list.tsv")]; X={}
    for n in names:
        if os.path.exists(f"{W}/{Dn}/{n}.npy"): X[n]=piece(np.load(f"{W}/{Dn}/{n}.npy").astype(float),int(way))
    np.savez(f"{W}/{out}.npz",**X); print(len(X),"pieces,",len(NAMES),"measures")
