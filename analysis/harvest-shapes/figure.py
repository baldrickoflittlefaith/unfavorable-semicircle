"""python figure.py OUTFOLDER   Run like shapes_low.py, after it. -> shapes.png (measured and calculated), tone.png (how the low byte draws lines)"""
from shapes_low import *; from PIL import Image, ImageDraw, ImageFont
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT=sys.argv[1]; q=np.load("plow.npy"); p,sg=q[:4],q[4]; BG="#0c0c0c"; INK="#e8e6e1"; MU="#a3a19b"; BL="#3987e5"; OR="#d95926"
F=lambda n: ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf",n)
R=np.arange(-48,49); idx=((r0+R)[:,None]*W+i0+np.arange(-50,170)).round().astype(int); full=np.arange(idx.min(),idx.max()+1); C=calc(full,0,p,sg)[:,3:6].mean(1)[idx-idx.min()]
def meas(k): a=N0+int(k*W); w=np.stack([np.array(P5[(a+j[0])*8:(a+j[-1]+1)*8],float).reshape(-1,8)[j-j[0],3:6].mean(1) for j in idx]); return w
im=Image.new("RGB",(1000,1130),BG); d=ImageDraw.Draw(im)
def put(a,x,y): lo,hi=np.percentile(a[:,50:160],(3,97)); im.paste(Image.fromarray((np.clip((a-lo)/(hi-lo),0,1)*255).astype("u1")).resize((490,460),Image.BOX if 0 else 0),(x,y))
d.text((0,6),"Measured",font=F(36),fill=INK); d.text((510,6),"Calculated",font=F(36),fill=INK)
for n,(k,t) in enumerate(((0,"5:45:48, the shape used for the fit"),(-7600,"5:01:07, predicted, nothing changed"))): y=60+n*535; put(meas(k),0,y); put(C,510,y); d.text((0,y+468),t,font=F(34),fill=MU)
im.save(OUT+"/shapes.png")
plt.rcParams.update({"figure.facecolor":BG,"axes.facecolor":BG,"savefig.facecolor":BG,"text.color":INK,"axes.labelcolor":MU,"xtick.color":MU,"ytick.color":MU,"axes.edgecolor":"#3a3936","font.size":26,"font.family":"DejaVu Sans"})
f,ax=plt.subplots(2,1,figsize=(10,9.6),sharex=True); u=np.arange(0,220.5,.05); s=104.2*np.sin(2*np.pi*u/W)
A=ax[0]; [A.axhline(v,color="#3a3936",lw=1) for v in range(0,113,16)]; A.plot(u,np.maximum(s,0),color=BL,lw=4); A.plot(u,np.where(s<0,s,np.nan),color=MU,lw=3,ls=":"); A.text(165,-62,"lost",color=MU,ha="center"); A.set_ylim(-110,118); A.set_yticks([0,48,96]); A.set_title("Units above the lowest number",loc="left",fontsize=27)
A=ax[1]; z=np.floor(np.maximum(s,0))%16; z[1:][np.diff(z)<-8]=np.nan; A.plot(u,z,color=OR,lw=3); A.set_yticks([0,8,15]); A.set_ylim(-1,17); A.set_title("Its last four bits, which restart every 16 units",loc="left",fontsize=27); A.set_xlabel("Place in the row, 220.5 samples of the file"); A.set_xlim(0,220.5)
for A in ax: A.spines[["top","right"]].set_visible(False)
f.tight_layout(); f.savefig(OUT+"/tone.png",dpi=100)
print("likeness, 5:01:07: %.3f"%cor(calc(rows(0),0,p,sg)[:,3:6].mean(1)[bright(rows(0))],np.array([P5[(N0-int(7600*W)+j)*8+3:(N0-int(7600*W)+j)*8+6].astype(float).mean() for j in rows(0)])[bright(rows(0))]))
