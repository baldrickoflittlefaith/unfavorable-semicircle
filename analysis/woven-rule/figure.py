"The figure: first picture, second picture, and the rule or what it cannot reach.   nice PY -B analysis/woven-rule/figure.py"
from lib import *
from PIL import ImageDraw, ImageFont
W,GAP,X0=330,16,16; C=Image.new("RGB",(3*(W+GAP)+GAP,1140),(12,12,12)); d=ImageDraw.Draw(C); f=ImageFont.load_default(17); s=ImageFont.load_default(15)
def put(q,x,y,t,big=None):
    if big: d.text((x,y-46),big,fill=(232,232,232),font=f)
    d.text((x,y-24),t,fill=(170,170,170),font=s); h=round(W*q.shape[0]/q.shape[1]); C.paste(Image.fromarray(np.clip(q,0,255).astype(np.uint8)).resize((W,h),0),(x,y))
for i,(k,t) in enumerate((("GOLDEN top left","GOLDEN, top left"),("GOLDEN bottom right","GOLDEN, bottom right"),("HARVEST top left","HARVEST, top left"))):
    a=get(k); A,D=a[::2,::2],a[1::2,1::2]; x=X0+i*(W+GAP); H=round(W*A.shape[0]/A.shape[1]); ys=[56,56+H+30,56+2*(H+30)] if i!=1 else [56,56+H+30,56+2*(H+30)]
    put(A,x,ys[0],"first picture, one pixel in four",t)
    if k[0]=="G":
        R=A.copy(); R[R==128]=0; put(R,x,ys[1],"the first after the rule: 128 becomes 0"); put(D,x,ys[2],"second picture")
    else:
        put(D,x,ys[1],"second picture"); c=cls(a.shape[:2]); L=(a.max(2)>40)[...,None]*1.; u=smooth(L,c<3,3)[::2,::2,0]; v=smooth(L,c==3,3)[::2,::2,0]; m=np.full((*u.shape,3),30.); m[(u>.5)&(v>.5)]=(110,110,110); m[(u<.1)&(v>.5)]=(255,150,40); m[(v<.1)&(u>.5)]=(60,150,255); put(m,x,ys[2],"gray: lit in both. orange: only in the second")
C=C.crop((0,0,C.width,56+3*324+2*30-0+12)) if 0 else C
b=np.asarray(C); r=np.nonzero((b!=12).any((1,2)))[0].max(); C=C.crop((0,0,C.width,min(C.height,r+14))); C.save("analysis/woven-rule/woven-rule.png"); print(C.size)
