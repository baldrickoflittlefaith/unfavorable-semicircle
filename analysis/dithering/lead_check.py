# Written separately. python -B analysis/dithering/lead_check.py > analysis/dithering/lead_check.txt (from the project folder)
import numpy as np, glob
from PIL import Image
S="viewer/composites/"
h=np.fromfile(S+"one-offs/harvest.rgb",np.uint8); h=h[:len(h)//2250*2250].reshape(-1,750,3).astype(int)
d=np.abs(h[:,1:]-h[:,:-1]).max(2); lit=np.maximum(h[:,1:],h[:,:-1]).max(2)>60
v=np.array([(d[:,c][lit[:,c]]>30).mean() if lit[:,c].any() else np.nan for c in range(749)])
same=np.where(v<.005)[0]; print("HARVEST",h.shape,"| columns that equal the next one:",len(same),"; first",same[:6].tolist(),"; steps between them",sorted(set(np.diff(same).tolist())),"; next most alike pair differs in %.2f of lit places"%np.sort(v)[len(same)])
g=np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB")).astype(int); print("GOLDEN",g.shape)
D=np.concatenate([np.fromfile(S+f"series/dual-{i}.rgb",np.uint8) for i in range(10)]).reshape(-1,3); D=D[:len(D)//2*2].reshape(-1,2,3).mean(1)
n=min(len(D),g.shape[0]*g.shape[1]); G=g.reshape(-1,3)[:n]; D=D[:n]; w=g.shape[1]; y,x=np.divmod(np.arange(n),w); on=(y%2==1)&(x%2==1)
pure=(np.minimum(np.minimum(abs(G),abs(G-128)),np.minimum(abs(G-255),abs(G-192)))<8).all(1)
for s in (0,1,2,5,100,769,1538,5000):
    m=(np.abs(G-np.roll(D,s,0)).max(1)<=6)&~pure; print(f"DUAL slid by {s:5}: {m.sum():4} matches, {(m&on).sum():4} on odd row and odd column")
