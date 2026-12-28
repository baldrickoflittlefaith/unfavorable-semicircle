import subprocess,numpy as np; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import sys; f, OUT = sys.argv[1:3]   # relock_rows.py RELOCK.webm WORK_DIR: rows of 1/61 s
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-map","0:a:0","-f","f32le","-"],capture_output=True).stdout,"<f4").reshape(-1,2); sr=44100
np.save(OUT+"/relock44.npy",a); L=sr/61; n=int(len(a)/L)-1; M=240
t=(np.arange(n)[:,None]+np.arange(M)/M)*L; I=np.stack([np.interp(t.ravel(),np.arange(len(a)),a[:,c]).reshape(n,M) for c in (0,1)]).astype("f4"); np.save(OUT+"/ras.npy",I); print(I.shape,len(a)/sr)
# gate position over time; row energy in gate and out
for r0 in range(0,n-600,9000): e=np.abs(np.diff(I[0,r0:r0+600],axis=1)).mean(0); m=np.abs(I[0,r0:r0+600]).mean(0); g=np.flatnonzero(m<.4*np.median(m)); print(r0,"quiet columns",(g.min(),g.max(),len(g)) if len(g) else None, "mean",I[:,r0:r0+600].mean((1,2)).round(3))
E2=I.std(2).mean(0); q=E2<.3*np.median(E2); s=np.flatnonzero(q[1:]&~q[:-1]); print("quiet row runs start",s[:60]); print("gaps",np.diff(s)[:60])
X=I-I.mean(2,keepdims=True); X/=X.std(2,keepdims=True)+1e-6
for c in (0,1):
    for r0 in (3000,40000,80000):
        x=X[c,r0:r0+4000]; print("side",c,r0,"row likeness at lags",[(k,round(float((x[k:]*x[:-k]).mean()),3)) for k in (1,2,3,4,5,8,10,16,20,50,100,482,491,492,982)])
print("L with R same row",[round(float((X[0,r:r+4000]*X[1,r:r+4000]).mean()),3) for r in (3000,40000,80000)])
