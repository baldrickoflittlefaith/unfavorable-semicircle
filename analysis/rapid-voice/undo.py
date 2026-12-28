"""Step 3: ways of undoing the damage, judged by known damaged speech.  PY -B analysis/rapid-voice/undo.py WORK > analysis/rapid-voice/undo.txt"""
import sys,numpy as np; from scipy.signal import stft,istft,butter,sosfiltfilt; from scipy.ndimage import uniform_filter,minimum_filter1d,uniform_filter1d
SR=44100; N=1024
F=lambda x:stft(x,SR,nperseg=N,noverlap=N*3//4)[2]
def I(Z,n): y=istft(Z,SR,nperseg=N,noverlap=N*3//4)[1]; return np.pad(y,(0,max(0,n-len(y))))[:n]
f=np.fft.rfftfreq(N,1/SR); lowcut=butter(4,85,"high",fs=SR,output="sos"); lowpass=butter(4,82,"low",fs=SR,output="sos")
def a_cut(x): return sosfiltfilt(lowcut,x)
def b_gate(x):
    """the rumble hides the sound except near its passages through the middle: what is left there counts more"""
    m=np.clip(sosfiltfilt(lowpass,x),-.94,.94)/.945; w=1-m*m; e=a_cut(x)*w; return e/np.sqrt(uniform_filter1d(w*w,2205)+.02)
def wiener(x,k=2.):
    Z=F(x); P=uniform_filter(np.abs(Z)**2,(3,5)); fl=uniform_filter1d(minimum_filter1d(P,170,axis=1),170,axis=1)*k; return I(Z*np.maximum(1-fl/np.maximum(P,1e-12),.08),len(x))
def onebit(x,h=.104,it=40,limit=0.):
    """looks for the smoothest sound (few loud tones, even noise of strength h) whose sum with the rumble has RAPID's sides; z = the sum before it was cut"""
    from scipy.special import log_ndtr
    b=np.where(x>=0,1.,-1.); y=x/.945; m=sosfiltfilt(lowpass,y)*1.2; nb=h*h*np.sum(np.hanning(N)**2)/(np.hanning(N).sum()**2)
    for i in range(it):
        u=np.clip((b*m-limit)/h,-30,30); z=m+b*h*np.exp(-u*u/2-.9189385-log_ndtr(u)); Z=F(z); P=uniform_filter(np.abs(Z)**2,(3,3)); G=np.maximum(1-nb/np.maximum(P,1e-14),0); G[f>9000]=0; m=I(Z*G,len(x))
    return a_cut(m)
WAYS={"as it is, low part cut":a_cut,"near the middle only":b_gate,"steady noise taken off":lambda x:wiener(a_cut(x)),"middle only, then noise off":lambda x:wiener(b_gate(x)),"found from the sides":onebit,"from the sides, then noise off":lambda x:wiener(onebit(x))}
E15=np.geomspace(200,4000,16)
def curves(x):
    Z=np.abs(stft(x,SR,nperseg=1323,noverlap=1323-441)[2])**2; q=np.fft.rfftfreq(1323,1/SR); return np.sqrt(np.array([Z[(q>=a)&(q<max(b,a+34))].sum(0) for a,b in zip(E15,E15[1:])]))
def likeness(x,clean):
    A,B=curves(x),curves(clean); n=min(A.shape[1],B.shape[1])//40; A,B=[Q[:,:n*40].reshape(15,n,40) for Q in (A,B)]; loud=B.sum((0,2)); k=loud>np.quantile(loud,.3); A,B=[(Q-Q.mean(2,keepdims=True)) for Q in (A[:,k],B[:,k])]; return float(np.mean((A*B).sum(2)/np.sqrt((A*A).sum(2)*(B*B).sum(2)+1e-20)))
if __name__=="__main__":
    W=sys.argv[1]; names=[l.split("\t") for l in open(W+"/list.tsv")]; names=[r[0] for r in names if r[1] in("reading","list") and r[2]=="train"][:int(sys.argv[2]) if len(sys.argv)>2 else None]; T={k:[] for k in WAYS}; wrong=[]
    for n in names:
        x=np.load(f"{W}/d/{n}.npy").astype(float); c=np.load(f"{W}/k/{n}.npy").astype(float); wrong.append(likeness(a_cut(x),np.roll(c,7*SR)))
        for k,w in WAYS.items(): T[k].append(likeness(w(x),c))
        print(n,*[f"{T[k][-1]:.3f}" for k in WAYS],sep="\t",flush=True)
    print("MEAN over",len(names)); [print(f"{k}\t{np.mean(v):.3f}\tbetter than the first in {np.mean(np.array(v)>np.array(T['as it is, low part cut'])):.2f}") for k,v in T.items()]; print(f"against the same speech 7 s later\t{np.mean(wrong):.3f}")
