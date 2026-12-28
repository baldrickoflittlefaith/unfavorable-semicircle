"""Check V1. VENV/python -I speechlike.py VOICEHUNT EDGES FOLD OUT.tsv"""
import sys,subprocess,glob;sys.path.insert(0,sys.argv[1]);from vlib import *
from scipy.linalg import solve_toeplitz
def rd(p,ss=0,t=None):
    q=subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",p,"-vn","-af","pan=mono|c0=c0","-ar","16000","-f","f32le","-"],capture_output=True).stdout;return np.frombuffer(q,np.float32).copy()
def dur(p):return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout)
n=36000;m=np.load(sys.argv[2])["med"];S=np.load(sys.argv[3])["S0"].copy();S[35]-=798;G={}
def rs(v):
    F=np.fft.rfft(v);k=int(round(len(v)*16000/44100))//2*2;return np.fft.irfft(F[:k//2+1],k)*k/len(v)/32768
G["DEPTH"]=[rs(m[j][S[j]:S[j]+99328])[:n] for j in range(100)]
v=np.load(sys.argv[1]+"/inputs/voice-reading-16k.npy").astype(np.float32);G["the voice"]=[v[a:a+n] for a in range(0,len(v)-n,n) if np.abs(v[a:a+n]).max()>.02*np.abs(v).max()]
E="one-offs/second-channel/";sp=rd(glob.glob(E+"ZUFCHO*.webm")[0]);z=rd(glob.glob(E+"CREM*.webm")[0]);G["ZUFCHO left"]=[sp[a:a+n] for a in range(0,len(sp)-n,n//6)];G["CREM"]=[z[a:a+n] for a in range(0,len(z)-n,n)]
Y2="archive-org/unfavorablesemicircle_201912/youtube2/";NS=("LOCUS 0","JALVINSACH","DUAL 0","CULLET","LOCK left")
for k,p in zip(NS,(Y2+"♐LOCUS 0-*.webm",E+"JALVINSACH*",Y2+"♐DUAL 0-*.webm","one-offs/ot-channel/*CULLET.mp4","one-offs/first-channel/♐LOCK*.mkv")):
    p=glob.glob(p)[0];d=dur(p);G[k]=[rd(p,(i+.5)*d/40,2.3) for i in range(40)]
ast=AST();vad=VAD();sx=ast.lab.index("Speech")
def meas(x):
    x=x[:n]-x[:n].mean();h=160;f=np.lib.stride_tricks.sliding_window_view(x,640)[::h];e=np.sqrt((f**2).mean(1));L=e>.4*np.percentile(e,95);w=np.hanning(640);p0=[];pk=[];fo=[];fr=np.fft.rfftfreq(2048,1/16000);rw=np.fft.irfft(np.abs(np.fft.rfft(w,2048))**2);rw/=rw[0]
    for q in f:
        F=np.abs(np.fft.rfft((q-q.mean())*w,2048))**2+1e-12;r=np.fft.irfft(F*(fr<1500))[:300];r=r/r[0]/rw[:300];i=40+int(r[40:267].argmax());pk.append(r[i]);p0.append(16000/i)
        y=np.fft.irfft(F[:513],1024)[:11].copy();y[0]*=1.001;A=np.r_[1,-solve_toeplitz(y[:10],y[1:11])];ro=np.roots(A);g=np.sort(np.angle(ro[(ro.imag>0)&(np.abs(ro)>.8)])*4000/np.pi);g=g[(g>200)&(g<3000)][:2]
        fo.append(list(g)+[np.nan]*(2-len(g)))
    p0,pk,fo=map(np.array,(p0,pk,fo));V=L&(pk>.5);d=np.diff(np.r_[0,V,0].astype(int));mv=[np.std(12*np.log2(p0[a:b])) for a,b in zip(np.flatnonzero(d==1),np.flatnonzero(d==-1)) if b-a>=8]
    E=np.abs(np.fft.rfft((e-e.mean())*np.hanning(len(e)),1024))**2;q=np.fft.rfftfreq(1024,.01)
    return V.sum()/max(L.sum(),1),np.median(mv) if mv else np.nan,E[(q>=3)&(q<=8)].sum()/E[(q>=.5)&(q<=20)].sum(),np.nanmean([np.nanstd(12*np.log2(fo[L][:,k])) for k in (0,1)])
NM=("pitched","pitch moves","3-8 a second","resonances move","detector","tagger");T={}
for k,l in G.items():
    l=[x[:n] for x in l if len(x)>=n and x[:n].std()>1e-4];Y=torch.from_numpy(np.stack([np.tile(x,5)[:N] for x in l]).astype(np.float32)).to(D);Y=norm(Y)[0];pv=[];pa=[]
    for i in range(0,len(Y),16):pv+=vad(Y[i:i+16]).mean(1).tolist();pa+=ast(Y[i:i+16]).sigmoid()[:,sx].tolist()
    T[k]=np.array([meas(x)+(a,b) for x,a,b in zip(l,pv,pa)])
o=open(sys.argv[4],"w");o.write("group\tpieces\t"+"\t".join(f"{a}: 10%, middle, 90%" for a in NM)+"\n");T["all non-speech"]=np.concatenate([T[k] for k in NS])
for k,R in T.items():o.write(f"{k}\t{len(R)}\t"+"\t".join(" ".join("%.2f"%v for v in np.nanpercentile(R[:,i],[10,50,90])) for i in range(6))+"\n")
for i,a in enumerate(NM):
    q=np.nanmedian(T["DEPTH"][:,i]);v=np.nanpercentile(T["the voice"][:,i],[10,90]);u=np.nanpercentile(T["all non-speech"][:,i],[10,90]);o.write(f"{a}: DEPTH {q:.2f}, like the voice {v[0]<=q<=v[1]}, unlike the non-speech {not u[0]<=q<=u[1]}\n")
