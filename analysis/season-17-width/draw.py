"""draw.py : season 17 as posted and as placed 116 wide (the run with the highest score of the 26 widths). Slate: places left empty. Red bars: rows whose pairs with the row above are expected right in less than half. From the project folder"""
import os,numpy as np
from PIL import Image
W,k,SL=116,6,(70,84,99); f='work/season-17-width/all/true-116.npz'; f=f if os.path.exists(f) else 'analysis/season-17-width/layouts/true-116.npz'
z=np.load(f); p=z['pos'].astype(int); p=p-p[0]; x=np.clip(z['x'],0,255); c=z['cer']; n=len(p); H=p[-1]//W+1
a=np.tile(np.array([255,255,255.]),(H*W,1)); a[:n]=x; b=np.tile(np.array(SL,float),(H*W,1)); b[p]=x; r=p//W; bad=0
G=Image.new('RGB',(2*W*k+3*k+4*k,H*k),(255,255,255))
for j,v in enumerate((a,b)): G.paste(Image.fromarray(v.reshape(H,W,3).astype(np.uint8)).resize((W*k,H*k),0),(j*(W+3)*k,0))
for i in range(H):
    m=c[r==i]; u=np.nanmean(m) if np.isfinite(m).any() else 0
    if u<.5: G.paste((220,40,40),((2*W+4)*k,i*k,(2*W+7)*k,i*k+k)); bad+=1
G.save('analysis/season-17-width/season-17-placed.png'); print(f'{n} videos, {p[-1]+1-n} places left empty ({(p[-1]+1-n)/(p[-1]+1):.0%}), {H} rows, {bad} of them uncertain:',[i for i in range(H) if not np.isfinite(c[r==i]).any() or np.nanmean(c[r==i])<.5])
