import csv,numpy as np,os,glob,subprocess
D='/tmp/work/hunt/pictures/'
R=list(csv.DictReader(open(D+'../videos.csv')));N=len(R)
F=np.zeros((N,3750),np.uint8);ok=np.zeros(N,bool)
for p in range(3):F[p::3]=np.load(D+f'yuv{p}.npy');ok[p::3]=np.load(D+f'ok{p}.npy')
for i in np.where(~ok)[0]:
    y=R[i]['youtube_id'];d=os.path.dirname(R[i]['path'])
    c=[os.path.join(d,f) for f in os.listdir(d) if y in f and not f.endswith('.m4a')]
    for f in c:
        b=subprocess.run(['ffmpeg','-v','error','-nostdin','-i','file:'+f,'-an','-frames:v','31','-vf','scale=50:50','-pix_fmt','yuv420p','-f','rawvideo','-'],capture_output=True).stdout
        n=len(b)//3750
        if n: F[i]=np.frombuffer(b[(n-1)*3750:n*3750],np.uint8);ok[i]=1
print('missing',np.where(~ok)[0])
Y=F[:,:2500];U=F[:,2500:3125];V=F[:,3125:]
def med(a):return np.median(a,1).astype(np.float32)
y,u,v=med(Y),med(U),med(V)
Yc=1.164383*(y-16);rgb=np.stack([Yc+1.596*(v-128),Yc-.3918*(u-128)-.813*(v-128),Yc+2.0172*(u-128)],1).clip(0,255)
dev=np.abs(Y.astype(np.int16)-y[:,None]);k=dev.argmax(1);depth=y-Y[np.arange(N),k].astype(float)
kmin=Y.argmin(1);d2=y-Y.min(1).astype(float)
wid=(dev>3).sum(1)
np.savez(D+'tab.npz',y=y,u=u,v=v,rgb=rgb,dx=kmin%50,dy=kmin//50,depth=d2,wid=wid,ok=ok,
  std=Y.astype(np.float32).std(1),season=np.array([int(r['season'] or 99) for r in R]),num=np.array([int(r['number']) if r['number'].isdigit() else -1 for r in R]),
  ch=np.array([r['char'] for r in R]),t=np.array([int(r['time_utc_epoch'] or 0) for r in R]),
  mrgb=np.array([[int(r[c] or -1) for c in 'rgb'] for r in R]))
S=np.array([int(r['season'] or 99) for r in R]);
meta=np.array([[int(r[c] or -1) for c in 'rgb'] for r in R])
for s in np.unique(S):
    m=(S==s)&ok
    print(s,m.sum(),'mean|rgb-csv|',np.abs(rgb[m]-meta[m]).mean(0).round(1) if s<99 else '','nodot(depth<=4)',(d2[m]<=4).sum(),'med depth',np.median(d2[m]),'wid',np.median(wid[m]),'dx',np.percentile(kmin[m]%50,[0,50,100]),'dy',np.percentile(kmin[m]//50,[0,50,100]),'y',np.percentile(y[m],[1,50,99]))
