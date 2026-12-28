"""The ten sounds in order: 574016, then the rest of sound 1 from DEPTH. VENV/python -I join.py EDGES FOLD 574016.mp4 SW.npz OUTDIR [VOICEHUNT: left channel only, cleaned with its denoise() like clip 09-574016-twelve-words-cleaned]"""
import sys,subprocess,wave,numpy as np
from scipy.signal import stft,istft,resample_poly
R=44100;m=np.load(sys.argv[1])["med"].astype(float);S=np.load(sys.argv[2])["S0"]
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[3],"-vn",*(["-af","pan=mono|c0=c0"] if len(sys.argv)>6 else ["-ac","1"]),"-ar","44100","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(float)
P=4094+9*101529;s=m[0][S[0]:S[0]+99328];d=max(range(-300,301),key=lambda d:float(x[P+1100+d:P+11000+d]@s[1100:11000]));a=2048;f=4096;r=np.linspace(0,1,f);g=float(x[P+d+a:P+d+a+f]@s[a:a+f]/(s[a:a+f]@s[a:a+f]))
y=np.r_[x[:P+d+a],x[P+d+a:P+d+a+f]*(1-r)+s[a:a+f]*r,s[a+f:]];print("sound 1 starts at sample",P+d,"level against 574016 %.4f"%g,"| joined length %.2f s"%(len(y)/R))
def save(n,v):
    w=wave.open(n,"wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes(np.clip(v,-32768,32767).astype(np.int16).tobytes());w.close()
def clean(v,q=None,lo=70):
    f_,_,Z=stft(v,R,nperseg=2048,noverlap=1536);M=np.abs(Z);q=np.percentile(M,35,axis=1) if q is None else q;k=np.ones((3,5))/15
    from scipy.ndimage import uniform_filter;G=np.clip(1-1.8*q[:,None]/(uniform_filter(M,(3,5))+1e-9),.05,1);G[f_<lo]=0;return istft(Z*G,R,nperseg=2048,noverlap=1536)[1][:len(v)]
if len(sys.argv)>6:
    sys.path.insert(0,sys.argv[6]);import vlib
    def clean(v):u=resample_poly(v,160,441).astype(np.float32);u=u-u.mean();u=vlib.denoise(vlib.torch.from_numpy(u)[None].to("cuda"))[0].cpu().numpy();return resample_poly(u,441,160)[:len(v)]
O=sys.argv[5];save(O+"/joined.wav",y);c=clean(y);c*=.8*32767/np.percentile(np.abs(c),99.9);save(O+"/joined_clean.wav",c)
# the word: every whole event lined up, stretched onto the most typical one, and the middle spectrum taken
z=np.load(sys.argv[4]);M=z["M"];who=z["who"];S=S.copy();S[35]-=798;k0=int(M.sum(1).argmin());E=[];CL={}
for g_ in range(0,100,8):      # eight sounds at a time, so the noise is judged over 18 s
    G=range(g_,min(100,g_+8));c_=clean(np.concatenate([m[j][S[j]:S[j]+99328] for j in G]));CL.update({j:c_[i*99328:(i+1)*99328] for i,j in enumerate(G)})
for j,p,q in who:E.append(CL[int(j)-1][int(p*R):int(q*R)])
B=[np.abs(stft(v,R,nperseg=2048,noverlap=1536)[2]) for v in E];e=np.geomspace(80,3000,25)*2048/R;L=[(lambda b:np.maximum(b,b.max()-30))(20*np.log10(np.stack([b[max(1,int(e[i])):int(e[i+1])+2].mean(0) for i in range(24)],1)+1e-6)) for b in B];L=[l-l.mean() for l in L];ref=L[k0];acc=[]
for l,b in zip(L,B):
    d=np.sqrt(((ref[:,None]-l[None])**2).mean(2));n,h=d.shape;D=np.full((n+1,h+1),1e18);D[0,0]=0
    for i in range(n):
        for j in range(h):D[i+1,j+1]=d[i,j]+min(D[i,j]+d[i,j],D[i,j+1],D[i+1,j])
    i,j=n,h;w=np.zeros_like(B[k0]);c_=np.zeros(n)
    while i and j:
        w[:,i-1]+=b[:,j-1]/np.sqrt((b**2).mean());c_[i-1]+=1;u=np.argmin((D[i-1,j-1]+d[i-1,j-1],D[i-1,j],D[i,j-1]));i,j=(i-1,j-1) if u==0 else (i-1,j) if u==1 else (i,j-1)
    acc.append(w/np.maximum(c_,1))
A=np.median(acc,0);ph=stft(E[k0],R,nperseg=2048,noverlap=1536)[2];Z=A*np.exp(1j*np.angle(ph))
for _ in range(60):v=istft(Z,R,nperseg=2048,noverlap=1536)[1];Q=stft(v,R,nperseg=2048,noverlap=1536)[2];Q=np.pad(Q,((0,0),(0,max(0,A.shape[1]-Q.shape[1]))))[:,:A.shape[1]];Z=A*np.exp(1j*np.angle(Q))
v=istft(Z,R,nperseg=2048,noverlap=1536)[1];nr=lambda q:q*.7*32767/np.abs(q).max();gap=np.zeros(int(.5*R));print("most typical event: sound %d, %.2f to %.2f s"%tuple(who[k0]),"| averaged",len(E));save(O+"/word.wav",np.r_[nr(v),gap,nr(v),gap,nr(v),gap*0,gap,gap,nr(E[k0])])
# single-word cuts of the joined piece, for the recognisers
b=np.sqrt(np.convolve(y**2,np.ones(2205)/2205,"same"))[::441];Lm=b>4000;dd=np.diff(np.r_[0,Lm.astype(int),0]);sg=[]
for p,q in zip(np.flatnonzero(dd==1),np.flatnonzero(dd==-1)):
    if sg and p-sg[-1][1]<18:sg[-1][1]=q
    elif q-p>=8:sg.append([p,q])
open(O+"/cuts.txt","w").write("\n".join(f"{p/100:.2f} {q/100:.2f}" for p,q in sg));print("words in it, s:",[(round(p/100,2),round(q/100,2)) for p,q in sg])
