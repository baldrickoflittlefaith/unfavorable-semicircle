"""RETIO's and RECOVER's pixels by four readings.   PY -B analysis/mnat-round15/colour_pixels.py NAME=FILE ... > analysis/mnat-round15/colour_pixels.txt     (CHECKS.txt, 7, added). With OUT=picture.png as the first word it also draws one frame of RETIO both ways."""
import sys,subprocess,numpy as np; from PIL import Image
A=sys.argv[1:]; out=A.pop(0)[4:] if A[0].startswith("OUT=") else None; pure=np.array([[r,g,b] for r in(0,255) for g in(0,255) for b in(0,255)],float); show=[]
def conv(Y,U,V,kr,kb,full):
    y=Y if full else (Y-16)*255/219; s=1 if full else 255/224; u,v=(U-128)*s,(V-128)*s; r=y+2*(1-kr)*v; b=y+2*(1-kb)*u; return np.stack([r,(y-kr*r-kb*b)/(1-kr-kb),b],-1)
for z in A:
    n,p=z.split("=",1); w,h=[int(x) for x in subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().strip(",").split(",")[:2]]
    a=np.frombuffer(subprocess.run(["nice","ffmpeg","-nostdin","-v","error","-threads","1","-i",p,"-map","0:v:0","-fps_mode","passthrough","-pix_fmt","yuv420p","-f","rawvideo","-"],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE).stdout,np.uint8).astype(float); m=w*h; c=m//4; a=a.reshape(-1,m+2*c); Y=a[:,:m].reshape(-1,h,w); U,V=[np.repeat(np.repeat(a[:,m+k*c:m+k*c+c].reshape(-1,h//2,w//2),2,1),2,2) for k in(0,1)]
    print(f"{n}: {len(a)} frames of {w} x {h}; brightness as stored: 0.5% {np.quantile(Y,.005):.0f}, 5% {np.quantile(Y,.05):.0f}, middle {np.median(Y):.0f}, 95% {np.quantile(Y,.95):.0f}, 99.5% {np.quantile(Y,.995):.0f}")
    for full in(0,1):
        for t,kr,kb in(("BT.601",.299,.114),("BT.709",.2126,.0722)):
            R=conv(Y,U,V,kr,kb,full); bad=((R<-10)|(R>265)).any(-1).mean(); d=np.sqrt(((R.clip(0,255)[::5,...,None,:]-pure)**2).sum(-1)).min(-1); print(f"   {'full' if full else 'narrow'} range, {t}: impossible {bad:.4f}; distance to the nearest pure colour: middle {np.median(d):.1f}, 80% {np.quantile(d,.8):.1f}",flush=True)
            if out and n=="RETIO" and t=="BT.601": show.append(np.kron(R[int(20*30)].clip(0,255).astype(np.uint8),np.ones((24,24,1),np.uint8)))
if show: Image.fromarray(np.concatenate([show[0],np.full((show[0].shape[0],24,3),255,np.uint8),show[1]],1)).save(out)
