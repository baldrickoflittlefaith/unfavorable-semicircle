"HARVEST, top left panel: the seam between the first picture and the turned copy, a control for the fit, and the figure. FOLDER as for turned3.py."
import sys;sys.path.insert(0,__file__.rpartition("/")[0])
from turned import *
from scipy.ndimage import map_coordinates
from PIL import Image,ImageDraw,ImageFont
p=np.load(sys.argv[1]+"/turn.npy");P1,P2=panel();a=P1.mean(2);dark=P1.max(2)<16;b=P2.mean(2)
t=np.deg2rad(p[0]);c,s=np.cos(t),np.sin(t);Y,X=np.mgrid[:159,:187]
def copy(dy=0,dx=0,z=a):
    y,x=Y-79.,X-93.;r,q=(c*y-s*x)/p[1]+p[3]+dy,(s*y+c*x)/p[2]+p[4]+dx
    return map_coordinates(z,[r,q],order=1,cval=0),(r>=0)&(r<=158)&(q>=0)&(q<=186)
from scipy.ndimage import uniform_filter
def split(dy,dx):
    T,i=copy(dy,dx);n=uniform_filter((T>40).astype(float),3);m=i&dark;L=b>40
    return L[m&(n>.6)].mean(),L[m&(n<.01)].mean(),(m&(n>.6)).sum(),(m&(n<.01)).sum()
print("second picture lit, where the first is black and the turned copy is full / empty: %.3f %.3f (%d and %d places)"%split(0,0))
o=[(dy,dx)+split(dy,dx)[:2] for dy in (-30,-20,-10,10,20,30) for dx in (-30,-20,-10,0,10,20,30)]
print("  with the copy moved by 10 to 30 cells, 42 ways: full %.3f at most, empty %.3f at least"%(max(x[2] for x in o),min(x[3] for x in o)))
pad=130;Yb,Xb=np.mgrid[:159+pad,:187];u=(Yb-p[3])*p[1];w=(Xb-p[4])*p[2];ry,rx=c*u+s*w+79,-s*u+c*w+93
known=(ry>=0)&(ry<=158)&(rx>=0)&(rx<=186);d=map_coordinates(dark.astype(float),[ry,rx],order=0,cval=0)>0
back=np.stack([map_coordinates(P2[...,i],[ry,rx],order=0,cval=0) for i in range(3)],2)
k=known&d;f=(back.mean(2)>40).astype(float);g=(a>40).astype(float)
cols=np.arange(4,183)
ker=lambda z,m:np.convolve(z*m,np.ones(5),"same")/np.maximum(np.convolve(m,np.ones(5),"same"),1)
lo=f[159:164].sum(0,where=k[159:164])/np.maximum(k[159:164].sum(0),1);ok=k[159:164].sum(0)>=2;up=g[154:159].mean(0)
r=[np.corrcoef(ker(np.roll(up,j),np.ones(187))[ok],ker(lo,ok*1.)[ok])[0,1] for j in range(-60,61)]
print("seam: last five rows of the first picture against the first five rows below it, from the turned copy: likeness %.2f over %d columns; with one row slid by up to 60: %d of 121 as good"%(r[60],ok.sum(),sum(x>=r[60] for x in r)))
F=ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans.ttf",34)
K=5;u8=lambda z:np.clip(z,0,255).astype(np.uint8)
big=lambda z:Image.fromarray(u8(z)).resize((z.shape[1]*K,z.shape[0]*K),0)
only=np.where(dark[...,None],P2,0)
ext=np.full((159+pad,187,3),70.);ext[k]=back[k];ext[known&~d]=70;ext[:159]=P1;ext=ext[:225]
gap=20;H=60;w0=187*K;W=Image.new("RGB",(2*w0+gap,2*H+159*K+225*K+gap),(255,255,255));D=ImageDraw.Draw(W)
for (x,y,im,s_) in ((0,0,big(P1),"1. First picture"),(w0+gap,0,big(P2),"2. Second picture"),(0,H+159*K+gap,big(only),"3. The second without the first"),(w0+gap,H+159*K+gap,big(ext),"4. The first, continued by the copy")):
    D.text((x+4,y+8),s_,(0,0,0),F);W.paste(im,(x,y+H))
def quad(corners,x0,y0,col):
    q=[]
    for (r_,q_) in corners:
        yy=(r_-p[3])*p[1];xx=(q_-p[4])*p[2];q.append((x0+(-s*yy+c*xx+93)*K,y0+(c*yy+s*xx+79)*K))
    return q
def clipline(im_x,im_y,q,col,h=159):
    for (x1,y1),(x2,y2) in zip(q,q[1:]+q[:1]):
        for v in np.linspace(0,1,900):
            x=x1+(x2-x1)*v;y=y1+(y2-y1)*v
            if im_x<=x<im_x+w0-3 and im_y<=y<im_y+h*K-3:D.ellipse((x-2,y-2,x+2,y+2),fill=col)
cor=[(0,0),(0,186),(158,186),(158,0)];B=(60,160,255)
clipline(w0+gap,H,quad(cor,w0+gap,H,B),B);clipline(0,2*H+159*K+gap,quad(cor,0,2*H+159*K+gap,B),B)
y=2*H+159*K+gap+159*K;D.line((w0+gap,y,2*w0+gap,y),fill=(255,140,0),width=4)
W.save("analysis/mnat-repo/pictures/harvest-turned-copy.png");print(W.size)
