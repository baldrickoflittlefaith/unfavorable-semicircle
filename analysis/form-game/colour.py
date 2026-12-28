"""1b. Our own coloured pictures through the same treatment, and where a block begins in C. python3 -B colour.py FORM2.npy TMP [stretched]"""
import sys; from common import *; import scipy.ndimage as nd, subprocess; T=sys.argv[2]; np.set_printoptions(precision=3,suppress=True,linewidth=220); R=44100; h,w=64,128
EQ=np.fft.irfft(1/np.fft.rfft(INV,1<<15))[:2048]; EQ/=np.sqrt((EQ**2).sum())
b0=np.asarray(x[EB-46*131072+131072*25+1024*110:EB-46*131072+131072*25+1024*124],float).reshape(-1,8); e=np.median(b0,0); f=np.abs(np.fft.rfft(e)); print("empty DXT1 blocks in the sound: median of 8 places",e,"| share of its power in the one tone of 5,512 Hz %.3f"%(f[1]**2/(f[1:]**2).sum()))
ALPHA={"FF FF 00..":[255,255]+[0]*6,"FF 00 00..":[255]+[0]*7,"00 FF FF..":[0]+[255]*7,"all FF":[255]*8}
def scene(seed,k=47):
    """k pictures, 512 x 256, 0 to 1: a sky with moving clouds, a hill, water or ground; every part has a random colour."""
    g=np.random.default_rng(seed); Y,X=np.mgrid[0:256,0:512]; n=lambda s,a=1:(lambda v:(v-v.mean())/v.std()*a)(nd.gaussian_filter(g.normal(size=(256,512)),s,mode="wrap")); c=g.uniform(.1,.95,(8,3)); hz=g.uniform(90,150); hill=(Y>g.uniform(10,60)+X*g.uniform(.5,1.5)); n1,n2,n3=n((8,24)),n(1.2),n((1,5)); patch=n(30)>.6; F=[]
    for i in range(k):
        t=np.clip(Y/hz,0,1)[...,None]; P=c[0]*(1-t)+c[1]*t; cl=np.clip(np.roll(n1,2*i,1)*.5,0,1)[...,None]; P=P*(1-cl*.7)+c[2]*cl*.7
        G=c[3]*(1+.25*np.roll(n3,3*i,1))[...,None]; P=np.where((Y>hz)[...,None],G,P); P=np.where((hill&(Y<hz+30))[...,None],c[4]*.5*(1+.4*n2)[...,None],P); P=np.where((patch&(Y>hz+20))[...,None],c[5]*(1+.2*n2)[...,None],P); F.append(np.clip(P+g.normal(0,.015,P.shape),0,1))
    return F
def dxt5(P,al):
    """a simple packer: ends of the block's colours along their main direction"""
    B=P.reshape(64,4,128,4,3).transpose(0,2,1,3,4).reshape(-1,16,3); m=B.mean(1,keepdims=True); D=B-m; C=np.einsum('bij,bik->bjk',D,D); v=np.linalg.eigh(C)[1][:,:,2]; v*=np.sign(v.sum(1,keepdims=True)+1e-9); t=np.einsum('bij,bj->bi',D,v); lo=np.clip(m[:,0]+v*t.min(1)[:,None],0,1); hi=np.clip(m[:,0]+v*t.max(1)[:,None],0,1)
    q=lambda c:(np.round(c[:,0]*31).astype(int)<<11)|(np.round(c[:,1]*63).astype(int)<<5)|np.round(c[:,2]*31).astype(int); a,b=q(hi),q(lo); s=(t-t.min(1)[:,None])/np.maximum(np.ptp(t,axis=1)[:,None],1e-9); ix=np.array([1,3,2,0])[np.round(s*3).astype(int)]; sw=a<b; a,b=np.where(sw,b,a),np.where(sw,a,b); ix=np.where(sw[:,None],ix^1,ix); ix=np.where((a==b)[:,None],0,ix)
    o=np.zeros((len(B),16),np.uint8); o[:,:8]=al; o[:,8]=a&255; o[:,9]=a>>8; o[:,10]=b&255; o[:,11]=b>>8
    for r4 in range(4): o[:,12+r4]=(ix[:,r4*4:r4*4+4]*np.array([1,4,16,64])).sum(1)
    return o.reshape(-1)
hp=ss.butter(2,20,"high",fs=R,output="sos"); lp=ss.firwin(301,15300,fs=R)
def treat(b,share=.18,name=None):
    s=ss.sosfilt(hp,b.astype(float)-127.5); s=ss.fftconvolve(s,EQ)[:len(s)]; s=np.clip(s/np.percentile(np.abs(s),100*(1-share)),-1,1)
    if name and "stretched" in sys.argv: s=np.load(T+"/own_%s.npy"%name)[0][:len(s)] if __import__("os").path.exists(T+"/own_%s.npy"%name) else s
    else: s=np.convolve(s,lp,"same")
    return s
class E: pass
def make(seed,al,k=47):
    F=scene(seed,k); b=np.concatenate([dxt5(P,ALPHA[al]) for P in F]); o=E(); o.b=b; o.rgb=np.array([P.reshape(64,4,128,4,3).mean((1,3)) for P in F]); return o
if __name__=="__main__":
    C=np.asarray(x[EC-47*131072:EC],float).reshape(-1,16); cov=lambda M:np.cov(M.T); cC=cov(C-0); mC=C.mean(0); sk=C.reshape(47,64,128,16)[:,2:22,75:125].reshape(-1,16); print("C: share clipped %.3f"%(np.abs(C)>.95).mean())
    for al in ALPHA:
        o=[make(s,al,8) for s in (1,2,3,4,5,6)]; M=np.concatenate([treat(q.b) for q in o]).reshape(-1,16); c0=cov(M); m0=M.mean(0); res=[]
        for j in range(16):
            cs=np.roll(c0,(j,j),(0,1)); i=np.triu_indices(16); far=(i[1]-i[0]>=0); res.append((r(cs[i],cC[i]),r(np.roll(m0,j),mC),j))
        res.sort(reverse=True); print("opaque as %-11s block begins at place j of 16 (covariance r, mean-pattern r, j):"%al,[(round(a,2),round(b,2),j) for a,b,j in res[:4]]," mean pattern best",[(round(b,2),j) for a,b,j in sorted(res,key=lambda t:-t[1])[:3]])
