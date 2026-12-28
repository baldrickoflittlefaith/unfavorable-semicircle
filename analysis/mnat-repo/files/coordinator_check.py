"""Separate check: are the colours of 574016 the first 900 frames of JALVINSACH, some left out?
Order-keeping alignment (dynamic programming) of 574016 with every stretch of 900 frames that starts at a multiple of 100.
Use: python3 coordinator_check.py 574016.mp4 JALVINSACH.mp4"""
import subprocess,sys,numpy as np
def col(p,n):
    a=["ffmpeg","-v","error","-nostdin","-i",p,"-an","-vf","scale=1:1:flags=area,format=rgb24","-fps_mode","passthrough","-frames:v",str(n),"-f","rawvideo","-"]
    return np.frombuffer(subprocess.run(a,stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,3).astype(float)
a=col(sys.argv[1],5000); b=col(sys.argv[2],30900); print("frames",len(a),len(b))
def cost(a,b):
    D=np.abs(a[:,None]-b[None]).mean(2); m=np.zeros(len(b)+1)
    for r in D:
        c=np.full(len(b)+1,np.inf); c[1:]=m[:-1]+r; m=np.minimum.accumulate(c)
    return m[-1]/len(a)
r=[(cost(a,b[s:s+900]),s) for s in range(0,30000,100)]; r.sort(); print("best stretches (mean difference of 255, first frame):",[(round(x,2),s) for x,s in r[:4]])
print("574016 backwards on the first 900: %.2f"%cost(a[::-1],b[:900]))
