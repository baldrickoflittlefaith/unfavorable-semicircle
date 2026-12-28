"""Frame averages of DUAL and FEND in Y, U, V, kept as fractions.  nice PYTHON -B analysis/dual-faces/decode.py WORK"""
import sys, glob, subprocess, numpy as np
W=sys.argv[1]; A="archive-org/unfavorablesemicircle_201912/youtube2"
def yuv(f, n=None):
    p=subprocess.Popen(["ffmpeg","-v","error","-nostdin","-threads","1","-i",f,*(["-frames:v",str(n)] if n else []),"-fps_mode","passthrough","-pix_fmt","yuv420p","-f","rawvideo","-"],stdout=subprocess.PIPE); o=[]
    while True:
        b=p.stdout.read(3750*4000)
        if not b: break
        x=np.frombuffer(b,np.uint8).reshape(-1,3750).astype(np.float32); o.append(np.stack([x[:,:2500].mean(1),x[:,2500:3125].mean(1),x[:,3125:].mean(1),x[:,:2500].std(1)],1))
    assert p.wait()==0; return np.concatenate(o)
def rgb(q): y,u,v=(q[:,0]-16)*255/219,(q[:,1]-128)*255/224,(q[:,2]-128)*255/224; return np.stack([y+1.402*v,y-.344136*u-.714136*v,y+1.772*u],1)
if __name__=="__main__":
    J=[("dual",v,"webm") for v in range(10)]+[("dual",5,"mp4"),("dual",9,"mp4")]+[("fend",v,"webm") for v in range(20)]
    for s,v,e in J:
        f=glob.glob(f"{A}/*{s.upper()} {v}-*.{e}")[0]; q=yuv(f); np.save(f"{W}/{s}-{v}-{e}.npy",q); r=np.fromfile(f"viewer/composites/series/{s}-{v}.rgb",np.uint8).reshape(-1,3); m=min(len(r),len(q))
        print(s,v,e,len(q),"frames; saved colours",len(r),"; apart by %.2f levels on average; grain in a frame %.2f"%(np.abs(rgb(q[:m])-r[:m]).mean(),np.median(q[:,3])),flush=True)
