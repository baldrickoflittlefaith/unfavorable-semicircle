# look for a pixel clock: narrow, stable lines with harmonics, in long-average spectrum of each distinct file
import json,glob,subprocess,numpy as np
D=json.load(open('distinct.json'));P='PROJECT_FOLDER/'
import os
idx={os.path.basename(f):f for f in glob.glob(P+'**/*',recursive=True)}
res=[]
for k,m in D.items():
    f=idx[m['files'][0]];dur=m['dur'];sr=m['sr'];nc=m['ch']
    N=1<<17
    acc=None;c=0
    for t in np.linspace(0,max(0,dur-12),6 if dur>12 else 1):
        b=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(t),'-i',f,'-t','12','-map','0:a:0','-f','f32le','-'],capture_output=True).stdout
        x=np.frombuffer(b,'<f4').reshape(-1,nc)
        for i in range(0,len(x)-N//2,N):
            y=x[i:i+N]
            if len(y)<N:y=np.pad(y,((0,N-len(y)),(0,0)))
            F=np.abs(np.fft.rfft(y*np.hanning(N)[:,None],axis=0))**2;F/=F.sum(0)+1e-9
            acc=F if acc is None else acc+F;c+=1
    fr=np.fft.rfftfreq(N,1/sr);out=[]
    for ch in range(nc):
        L=np.log(acc[:,ch]/c+1e-14);w=60;pad=np.pad(L,w,mode='reflect');med=np.median(np.lib.stride_tricks.sliding_window_view(pad,2*w+1),1);d=L-med
        lo=int(150/(sr/N));q=np.argsort(-d[lo:int(9000/(sr/N))])[:40]+lo;s=[]
        for j in q:
            if all(abs(j-z)>4 for z,_ in s):s.append((j,d[j]))
        out.append([(round(fr[j],2),round(float(v),1)) for j,v in s[:7]])
    print(m['files'][0][:26],*out,flush=True)
