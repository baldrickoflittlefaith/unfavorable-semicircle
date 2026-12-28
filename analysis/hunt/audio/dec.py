# streams each distinct soundtrack to base-block features: mean, sumsq, max, min per B samples per channel
import subprocess,sys,os,hashlib,glob,json,csv
import numpy as np
P='PROJECT_FOLDER/'
S='/tmp/work/hunt/audio/'
os.makedirs(S+'feat',exist_ok=True)
def files():
    L=[]
    for d in ['one-offs','brine','stabilitory-newing-BROTHER','stabilitory-newing-BELT']:
        for r,_,fs in os.walk(P+d):
            for f in fs:
                if f.rsplit('.',1)[-1] in('mp4','webm','mkv'): L.append(os.path.join(r,f))
    return sorted(L)
def info(f):
    j=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=sample_rate,channels','-of','json',f],capture_output=True).stdout)
    s=j.get('streams')
    return (int(s[0]['sample_rate']),int(s[0]['channels'])) if s else None
if __name__=='__main__':
    man=json.load(open(S+'man.json')) if os.path.exists(S+'man.json') else {}
    part=int(sys.argv[1]);tot=int(sys.argv[2])
    out=S+'man%d.json'%part
    M={}
    seen={}
    for i,f in enumerate(files()):
        if i%tot!=part: continue
        inf=info(f)
        if not inf: M[f]=None; print('noaudio',f); continue
        sr,ch=inf
        size=os.path.getsize(f)
        pr=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-i',f,'-map','0:a:0','-f','f32le','-'],stdout=subprocess.PIPE)
        h=hashlib.md5()
        B=16
        name=hashlib.md5(f.encode()).hexdigest()[:10]
        acc=[];rest=np.zeros((0,ch),'f4');n=0
        # switch to B=64 for very long
        dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
        if dur>4000: B=64
        raw=b''
        while True:
            b=pr.stdout.read(4*ch*1024*512)
            if not b: break
            h.update(b); raw+=b
            k=len(raw)//(4*ch*B)*(4*ch*B)
            x=np.frombuffer(raw[:k],'<f4').reshape(-1,B,ch); raw=raw[k:]
            n+=x.shape[0]
            acc.append(np.stack([x.mean(1),(x*x).mean(1),x.max(1),x.min(1)],1))
        a=np.concatenate(acc) if acc else np.zeros((0,4,ch),'f4')
        m=h.hexdigest()
        M[f]=dict(sr=sr,ch=ch,dur=dur,B=B,n=len(a),md5=m,name=name,adur=len(a)*B/sr)
        if m not in seen: np.save(S+'feat/'+m[:12]+'.npy',a.astype('f4')); seen[m]=f
        json.dump(M,open(out,'w'),ensure_ascii=False)
        print(os.path.basename(f),sr,ch,round(dur,1),round(len(a)*B/sr,1),m[:12],flush=True)
