import sys,subprocess,numpy as np,glob,re
f=sys.argv[1]; rgb=np.fromfile("viewer/composites/one-offs/cullet.rgb",np.uint8).reshape(-1,3).astype(int); print("frames in our colour file",len(rgb))
def snd(t,d,sr=48000):
    b=subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",f,"-t",str(d),"-map","a:0","-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(b,"<f4").astype(float)
OK=np.array([c for c in b"0123456789,\r\n"])
for t in (60,3000,9000,15000):
    x=snd(t,40); n=len(x)//160; best=None
    # one character = 160 samples at 48,000; read the middle of each, trying every starting point
    for ph in range(0,160,4):
        v=np.array([x[ph+160*k] for k in range(n-1)])*128+128
        r=np.abs(v[:,None]-OK).min(1).mean()
        if best is None or r<best[0]: best=(r,ph,v)
    r,ph,v=best; s="".join(chr(OK[np.abs(OK-a).argmin()]) for a in v)
    L=re.split(r"\r\n",s)[1:-1]; good=[tuple(map(int,l.split(","))) for l in L if re.fullmatch(r"\d{1,3},\d{1,3},\d{1,3}",l)]
    g=np.array([p for p in good if max(p)<256]); 
    # where in the video do these colours sit? slide the lines over the frames near this time
    seq=[tuple(map(int,l.split(","))) if re.fullmatch(r"\d{1,3},\d{1,3},\d{1,3}",l) else None for l in L]; idx=[i for i,p in enumerate(seq) if p and max(p)<256]; q=np.array([seq[i] for i in idx])
    c=int(t*28); res=[]
    for o in range(max(0,c-60000),min(len(rgb)-len(L)-1,c+60000)): res.append((np.abs(rgb[o+np.array(idx[:300])]-q[:300]).mean(),o))
    res.sort(); far=np.median([a for a,_ in res]); m=np.abs(rgb[res[0][1]+np.array(idx)]-q).max(1)
    print(f"t={t}s phase {ph} mean distance to an allowed character {r:.2f} | lines {len(L)}, well formed {len(g)} | best place frame {res[0][1]} (off by {res[0][0]:.1f}; next {res[1][0]:.1f}, typical {far:.1f}) | within 5: {(m<=5).mean():.2f} | e.g. {L[3:7]}")
