"""Exact shares of BRING's mixes, with the saving allowed for   -> steps.txt.   PY -B steps.py FOLDER_FOR_TEMPORARY_FILES"""
import sys,subprocess,glob,os; sys.path[:0]=["analysis/turned-cause"]
import decode as d; from decode import *
T=sys.argv[1]; f=glob.glob("one-offs/second-channel/*BRING*.webm")[0]
q=subprocess.run(["ffprobe","-v","error","-show_entries","packet=size","-select_streams","v","-of","csv=p=0",f],capture_output=True,text=True,stdin=subprocess.DEVNULL).stdout.split(); rate=int(sum(int(a.strip(",")) for a in q)*8/360.2/1000)
def saved(M):
    v=np.zeros((10806,3)); k=np.arange(10806)*2-3; o=(k>=0)&(k<n*n); v[o]=M.reshape(-1,3)[k[o]]; g=T+"/s.webm"
    subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","50x50","-r","30","-i","-","-c:v","libvpx","-b:v",f"{rate}k","-pix_fmt","yuv420p","-threads","1",g],input=np.repeat(np.round(v).astype(np.uint8),2500,0).tobytes())
    b=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",g,"-fps_mode","passthrough","-pix_fmt","yuv444p","-sws_flags","neighbor","-f","rawvideo","-"],stdin=subprocess.DEVNULL,capture_output=True).stdout
    c=np.frombuffer(b,np.uint8).reshape(-1,3,50,50)[:,:,8:42,8:42].mean((2,3)); Y,U,W=(c[:,0]-16)*255/219,(c[:,1]-128)*255/224,(c[:,2]-128)*255/224; return lay(np.stack([Y+1.402*W,Y-.344136*U-.714136*W,Y+1.772*U],1))
J=(cls(P)>=0)&ok
def heights(V):
    "raw heights by the reading of BRING: full greys and coloured pixels; share from each side, with error"
    b=np.median(V[J&(K==0)&(cls(P)==0)],0).mean(); w=np.median(V[J&(K==0)&(cls(P)==2)],0).mean(); S=(V-b)/(w-b); o=[]
    for nm,m,ch in(("black, white mixed in",(K==1)&(cls(P)==0)&(cls(C)==2),None),("white, black mixed in",(K==1)&(cls(P)==2)&(cls(C)==0),None),("coloured, black mixed in",(K==2)&(cls(C)==0),1),("coloured, white mixed in",(K==2)&(cls(C)==2),0)):
        m=m&J; v=S[m]; u=v.mean(1) if ch is None else np.array([r[p==ch].mean() for r,p in zip(v,P[m])]); u=u if nm.endswith("white mixed in") else 1-u; o.append((np.median(u),1.253*u.std()/len(u)**.5,len(u)))
    return b,w,o
print("rate kbit/s",rate); V=lay(rgb()); b,w,H0=heights(V); print("BRING black %.1f white %.1f"%(b,w),*["| %.4f+-%.4f (%d)"%a for a in H0])
b,w,H1=heights(lay(rgb(1))); print("MP4   black %.1f white %.1f"%(b,w),*["| %.4f+-%.4f (%d)"%a for a in H1])
def made(w1,w2):
    s=np.where(K==1,w1,np.where(K==2,w2,0))[...,None]; M=np.where(J[...,None],(1-s)*P+s*C,np.where(ok[...,None],np.clip(np.nan_to_num(X),0,1),0)); return saved(M*255)
cal=[]
for w1,w2 in((.16,.54),(.18,.58),(.2,.62),(3/16,37/64),(.2,.6)):
    b,w,h=heights(made(w1,w2)); cal.append((w1,w2,[a[0] for a in h])); print("made with %.4f %.4f: black %.1f white %.1f"%(w1,w2,b,w),*["| %.4f"%a[0] for a in h])
t=[]
for i in range(4):
    u=np.array([c[0 if i<2 else 1] for c in cal]); v=np.array([c[2][i] for c in cal]); g=np.polyfit(v,u,1); t.append((np.polyval(g,H0[i][0]),np.hypot(H0[i][1]*g[0],np.std(u-np.polyval(g,v)))))
print("allowed for the saving:",*["%.4f+-%.4f"%a for a in t]); m=[]
for i in(0,2): a,b=t[i],t[i+1]; W=np.array([a[1]**-2,b[1]**-2]); m.append(((a[0]*W[0]+b[0]*W[1])/W.sum(),W.sum()**-.5)); print("  share %d: %.4f+-%.4f, two sides apart %.1f errors"%(i//2+1,*m[-1],abs(a[0]-b[0])/np.hypot(a[1],b[1])))
for nm,a,b in(("3/16, 37/64",3/16,37/64),("1/5, 3/5",.2,.6),("30% then 40%",.18,.58),("half in linear light",.265,.735)): print("  %-22s %.1f and %.1f errors off"%(nm,(a-m[0][0])/m[0][1],(b-m[1][0])/m[1][1]))
