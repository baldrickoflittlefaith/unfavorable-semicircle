"""draw.py : the middle 1,800 videos of seasons 5, 16 and 7b, as placed at 100 and at the width with the highest score. S2_TMP, S4_TMP as for report.py. Writes widths.png"""
import os,csv,numpy as np
from PIL import Image,ImageDraw,ImageFont
T=[os.environ['S2_TMP']+'/all/',os.environ['S4_TMP']+'/all/']; H='analysis/free-width/'; K=6; font=lambda s:ImageFont.load_default(size=s)
B={r['case']:r for r in csv.DictReader(open(H+'best.tsv'),delimiter='\t') if r['kind']=='true'}; rows=[]
for S in ('5','16','7b'):
    ims=[]
    for W in (100,int(B[S]['best_width'])):
        n=f'{S}-{W}-true-0-1-0.npz'; z=np.load(next(t+n for t in T if os.path.exists(t+n))); p=z['pos'].astype(int); p=p-p.min(); h=p.max()//W+1; a=np.full((h*W,3),12,np.uint8); a[p]=np.clip(z['x'],0,255).astype(np.uint8)
        ims.append((f"Season {S}, {W} wide: score {float(B[S][f'score_{W}']):.3f}",Image.fromarray(a.reshape(h,W,3)).resize((W*K,h*K),Image.NEAREST)))
    rows.append(ims)
w=100*K+30+max(i[1][1].width for i in rows)+40; hh=[max(i.height for _,i in r)+50 for r in rows]; C=Image.new('RGB',(w,sum(hh)+20),'#0c0c0c'); d=ImageDraw.Draw(C); y=10
for r,h in zip(rows,hh):
    x=20
    for t,i in r: d.text((x,y),t,fill='#e8e8e8',font=font(20)); C.paste(i,(x,y+32)); x+=100*K+30
    y+=h
C.save(H+'widths.png',optimize=True); print(C.size)
