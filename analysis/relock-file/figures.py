"""Pictures for the report: map.png, tables.png. python -B figures.py"""
from lib import *
from sections import SEC,side
from PIL import Image,ImageDraw,ImageFont
BG=(12,12,12); FT="/usr/share/fonts"; import glob
fp=[p for p in glob.glob(FT+"/**/*.ttf",recursive=True) if "DejaVuSans.ttf" in p or "LiberationSans-Regular" in p or "NotoSans-Regular" in p][0]; F=lambda s:ImageFont.truetype(fp,s)
h=np.load(W+"/h.npy",mmap_mode="r"); COL={"T":(255,170,60),"L":(90,190,255),"N":(150,150,150),"Q":(105,105,105),"E":(200,110,220)}
NAME={"T":"rows that repeat (tables)","L":"left side only, or nearly","N":"even noise","Q":"quieter noise","E":"almost empty, short bursts"}
# map: four strips
X0,WD,H=40,1520,190; im=Image.new("RGB",(1600,4*(H+62)+190),BG); d=ImageDraw.Draw(im); per=313.; bins=WD; T=1251.6
for r in range(4):
    y0=20+r*(H+62)
    for px in range(WD):
        t=r*per+px*per/WD
        if t>=T-.3: break
        k=next((s[2] for s in SEC if s[0]<=t<s[1]),"Q"); s=np.array(h[int(t*SR):int((t+per/WD)*SR)]); v=np.minimum(s.std(0)/.33,1)*H/2; m=y0+H//2; d.line((X0+px,m-v[0],X0+px,m-2),fill=COL[k]); d.line((X0+px,m+2,X0+px,m+v[1]),fill=COL[k])
    for t in range(int(np.ceil(r*per/60))*60,int(min((r+1)*per,T))+1,60):
        x=X0+(t-r*per)*WD/per
        if x<1540: d.line((x,y0+H,x,y0+H+10),fill=(200,200,200)); d.text((x+4,y0+H+8),"%d:%02d"%(t//60,t%60),font=F(30),fill=(230,230,230))
y=4*(H+62)+30
for i,k in enumerate("TLNQE"): x=40+(i%3)*525; yy=y+(i//3)*56; d.rectangle((x,yy+4,x+30,yy+34),fill=COL[k]); d.text((x+42,yy),NAME[k],font=F(32),fill=(235,235,235))
d.text((40,y+112),"Upper half of each strip: left side. Lower half: right side.",font=F(30),fill=(200,200,200)); im.save("map.png")
# tables: places that pass, and controls
def lay(v,w,n,wide,high):
    v=v[:w*n].reshape(n,w).T; m=np.percentile(abs(v),97); return Image.fromarray(np.clip(128+115*v/m,0,255).astype("u1")).resize((wide,high),0).convert("RGB")
P=[(404.7,32,1,"6:44, left. Rows of 32 values"),(652.9,8,1,"10:52, right. Rows of 8 values"),(583.5,16,1,"9:43, right. Rows of 16 values"),(1075.6,20,0,"17:55, left. Rows of 20 values")]
P[0]=(404.7,32,0,P[0][3]); n=190; im=Image.new("RGB",(1600,6*260+20),BG); d=ImageDraw.Draw(im); rng=np.random.default_rng(1)
for i,(a,w,c,t) in enumerate(P):
    v=side(h,a,a+(w*n+w)/2773.)[c]; d.text((30,14+i*260),t,font=F(34),fill=(240,240,240)); im.paste(lay(v,w,n,1540,190),(30,62+i*260))
    if i==0: b=v[:len(v)//64*64].reshape(-1,64); q=np.roll(b[rng.permutation(len(b))].ravel(),0); q=np.concatenate([np.roll(x,int(rng.integers(64))) for x in q.reshape(-1,64)]); keep=q
d.text((30,14+4*260),"Control: the first sample in shuffled blocks",font=F(34),fill=(240,240,240)); im.paste(lay(np.resize(keep,32*n),32,n,1540,190),(30,62+4*260))
v=side(h,100,100+(33*n)/2773.)[0]; d.text((30,14+5*260),"1:40, left. Even noise, laid out in rows of 32",font=F(34),fill=(240,240,240)); im.paste(lay(v,32,n,1540,190),(30,62+5*260)); im.save("tables.png")
