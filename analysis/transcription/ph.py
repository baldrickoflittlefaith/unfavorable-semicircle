import sys,json,subprocess,numpy as np
S,V=sys.argv[1:]; seg=json.load(open(V+"/segments.json")); sr=16000
import glob
f=glob.glob(V+"/source/*9zdcg1wzGYU.mp4")[0]
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
np.save(S+"/ph/x.npy",x)
W=400;H=40;win=np.hanning(W)
def spec(a): 
    n=(len(a)-W)//H; return np.abs(np.fft.rfft(np.stack([a[i*H:i*H+W]*win for i in range(n)]),1024))**2
# noise = quiet stretch midway between items
B=[(100,500),(500,1000),(1000,1600),(1600,2500),(2500,3500),(3500,4900),(4900,6500),(6500,8000)]
fr=np.fft.rfftfreq(1024,1/sr); print("bands",B)
def band(P): return [round(10*np.log10(P[:,(fr>=a)&(fr<b)].mean()+1e-12),0) for a,b in B]
gaps=[x[int((s["start"]+s["length"]+.35)*sr):int((t["start"]-.2)*sr)] for s,t in zip(seg,seg[1:])]; gaps=[g for g in gaps if len(g)>W*3]
N=np.concatenate([spec(g) for g in gaps]); print("noise",band(N),"frames",len(N))
for s in seg: print(s["letter"],s["length"],[a-b for a,b in zip(band(spec(x[int(s["start"]*sr):int((s["start"]+s["length"])*sr)])),band(N))])
# spectrogram sheets, 0-5.5 kHz, noise floor subtracted in dB
from PIL import Image,ImageDraw
nf=N.mean(0); L={s["letter"]:s for s in seg}
def img(c):
    s=L[c]; a=x[int((s["start"]-.12)*sr):int((s["start"]+.75)*sr)]; P=10*np.log10(spec(a)/nf+1e-9)[:,:352]; g=np.clip(P/40,0,1)
    return Image.fromarray((g.T[::-1]*255).astype(np.uint8)).resize((g.shape[0],352))
for name,rows in dict(ee=["BPVDTZ","CEG3BE"],rest=["QU2W0O","HA8JKH","NMFSXL"]).items():
    ims=[[img(c) for c in r] for r in rows]; w=max(i.width for r in ims for i in r)
    O=Image.new("L",((w+8)*6,372*len(rows)),90); d=ImageDraw.Draw(O)
    for j,r in enumerate(ims):
        for k,i in enumerate(r): O.paste(i,(k*(w+8),j*372+18)); d.text((k*(w+8)+4,j*372+3),rows[j][k],fill=255); [d.line([(k*(w+8),j*372+18+352-int(h/5500*352)),(k*(w+8)+6,j*372+18+352-int(h/5500*352))],fill=255) for h in(1000,2000,3000,4000,5000)]
    O.save(f"{S}/ph/{name}.png"); print(O.size)
