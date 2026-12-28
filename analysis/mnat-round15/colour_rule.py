"""Which rule for colours do FOLD, RETIO and RECOVER need?   PY -B analysis/mnat-round15/colour_rule.py NAME=FILE ... > analysis/mnat-round15/colour_rule.txt     (marks in CHECKS.txt, 7)"""
import sys,subprocess,numpy as np; rng=np.random.default_rng(0)
def frames(p):
    w,h=[int(x) for x in subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().strip(",").split(",")[:2]]
    b=subprocess.run(["nice","ffmpeg","-nostdin","-v","error","-threads","1","-i",p,"-map","0:v:0","-fps_mode","passthrough","-f","rawvideo","-"],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE).stdout; n=w*h; c=((w+1)//2)*((h+1)//2); a=np.frombuffer(b,np.uint8); a=a[:len(a)//(n+2*c)*(n+2*c)].reshape(-1,n+2*c); return np.stack([np.median(a[:,:n],1),np.median(a[:,n:n+c],1),np.median(a[:,n+c:],1)],1),a[:,:n]
def rgb(q,kr,kb,full):
    y,u,v=q.T.astype(float); y,s=(y,1.) if full else ((y-16)*255/219,255/224); u,v=(u-128)*s,(v-128)*s; r=y+2*(1-kr)*v; b=y+2*(1-kb)*u; return np.stack([r,(y-kr*r-kb*b)/(1-kr-kb),b],1)
def width(c):
    c=c[1:]-c[1:].mean(0); d=lambda c:max((c[g:]*c[:-g]).sum()/np.sqrt((c[g:]**2).sum()*(c[:-g]**2).sum()) for g in range(5,555)); return d(c),np.mean([d(rng.permutation(c))<d(c) for _ in range(200)])
for z in sys.argv[1:]:
    n,p=z.split("=",1); q,Y=frames(p); tag=subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=codec_name,color_space,color_range","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip(); print(f"{n} ({tag}), {len(q)} frames; brightness as stored {q[:,0].min():.0f} to {q[:,0].max():.0f}, pixels under 16: {(Y<16).mean():.3f}, over 235: {(Y>235).mean():.3f}")
    for full in(0,1):
        o=[]
        for t,kr,kb in(("BT.601",.299,.114),("BT.709",.2126,.0722)): c=rgb(q,kr,kb,full); o.append(f"{t} {((c<-10)|(c>265)).any(1).mean():.4f}")
        print("   impossible colours,","full range:" if full else "narrow range:",", ".join(o))
    if n.startswith("FOLD"):
        for t,kr,kb in(("BT.601",.299,.114),("BT.709",.2126,.0722)): w,s=width(rgb(q,kr,kb,0).clip(0,255)); print(f"   best likeness of rows, {t}: {w:.3f}, higher than {s:.3f} of 200 random orders")
    print(end="",flush=True)
print("ADDED: share of the three numbers of a frame within 4 levels of 0 or of 255, and lowest and highest number")
for z in sys.argv[1:]:
    n,p=z.split("=",1); q,_=frames(p); q=np.unique(q,axis=0); o=[]
    for full in(0,1):
        for t,kr,kb in(("601",.299,.114),("709",.2126,.0722)): c=rgb(q,kr,kb,full); o.append(f"{'full' if full else 'narrow'} {t}: {(np.abs(c)<=4).mean():.2f} {(np.abs(c-255)<=4).mean():.2f} ({c.min():.0f} to {c.max():.0f})")
    print(f"  {n}: {len(q)} different colours |"," | ".join(o),flush=True)
