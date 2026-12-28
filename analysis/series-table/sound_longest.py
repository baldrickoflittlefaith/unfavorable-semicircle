"""Like sound.py, for the longest files: seconds louder than -60 dB, last such second, last second that is not digital silence, likeness of left and right."""
import json,pathlib,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
P=pathlib.Path(__file__).resolve().parents[2]; ix={}
for d in ("one-offs","archive-org","sources"):
    for f in (P/d).rglob('*'):
        if f.suffix in('.webm','.mp4','.mkv'): ix.setdefault(f.name,f)
def go(v):
    p=subprocess.Popen(['nice','ffmpeg','-v','error','-i',str(ix[v['file']]),'-map','0:a:0','-ac','2','-ar','8000','-f','f32le','-'],stdout=subprocess.PIPE)
    n=loud=last=lastany=0;ll=rr=lr=0.
    while True:
        b=p.stdout.read(64000)
        if not b:break
        a=np.frombuffer(b[:len(b)//8*8],'<f4').reshape(-1,2).astype(float);n+=1
        if np.abs(a).max()>0:lastany=n
        a=a-a.mean(0)
        if np.sqrt((a**2).mean(0)).max()>1e-3:loud+=1;last=n
        ll+=a[:,0]@a[:,0];rr+=a[:,1]@a[:,1];lr+=a[:,0]@a[:,1]
    return v['slug'],n,'loud',loud,'last loud',last,'last nonzero',lastany,'alike',round(lr/((ll*rr)**.5+1e-30),3)
vs=[v for v in json.load(open(P/'viewer/web/manifest.json'))['videos'] if v['slug'] in('moth-0','moth-5','moth-47','moth-55','neo','harvest','stem')]
with ThreadPoolExecutor(3) as e:
    for r in e.map(go,vs): print(*r,flush=True)
