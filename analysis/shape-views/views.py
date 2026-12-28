# usage: python views.py OUTDIR [NAME...]       six filled views and three X-rays of each shape
# Front = seen from blue 0, red to the right, green up (as in dual-layers/face-front.png). The others are the same camera walked round.
import sys,numpy as np,matplotlib; sys.path.insert(0,"analysis/shape-views")
from shapes import *
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from matplotlib import font_manager as fm
F=lambda s:ImageFont.truetype(fm.findfont("DejaVu Sans"),s); N=256; Z=520
R,G,B=np.eye(3); CAM={"FRONT (from blue 0)":(R,G,B),"BACK":(-R,G,-B),"LEFT SIDE (from red 0)":(-B,G,R),"RIGHT SIDE":(B,G,-R),"TOP (from green 255)":(R,B,-G),"BOTTOM":(R,-B,G)}   # right, up, away
disc=lambda r:np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r+.3
def nearest(Q,cam,r):
    """depth of the first surface met; holes up to about 2r wide are filled, outlines are not moved. nan = nothing there"""
    c=(Q-128)@np.stack(cam,1); x=np.clip((c[:,0]+128)*(N-1)/256,0,N-1).astype(int)+24; y=np.clip((128-c[:,1])*(N-1)/256,0,N-1).astype(int)+24; z=c[:,2]+128
    n=np.full((N+48,N+48),-1.); np.maximum.at(n,(y,x),256-z); n=nd.grey_erosion(nd.grey_dilation(n,footprint=disc(r)),footprint=disc(r)); n=n[24:-24,24:-24]
    m=nd.median_filter(n,5); h=np.where((n>=0)&(m>=0),m,n); return np.where(n>=0,256-h,np.nan)
def lit(H,sig=.8):
    b=~np.isnan(H); H=nd.zoom(np.where(b,H,0),2,order=0); b=nd.zoom(b.astype(float),2,order=0); w=nd.gaussian_filter(b,sig*2); s=-nd.gaussian_filter(H*b,sig*2)/np.maximum(w,.01); gy,gx=np.gradient(s); gy,gx=gy*2,gx*2
    n=1/np.sqrt(1+.12*(gx**2+gy**2)); l=np.clip(n*(.62-.17*gx-.17*gy)+.3*n,.12,1.15); b=nd.gaussian_filter(b,.8)>.5; D=np.where(b,-s,0); lo,hi=(np.percentile(D[b],[1,99]) if b.any() else (0,1))
    col=matplotlib.colormaps["turbo"](np.clip(.93-.86*(D-lo)/max(hi-lo,1),0,1))[...,:3]; return np.where(b[...,None],np.clip(col*(.30+.80*l[...,None]),0,1),.0),(lo,hi)
def xray(P,Q,cam):
    c=(Q-128)@np.stack(cam,1); h=np.zeros((N,N)); np.add.at(h,(np.clip((128-c[:,1])*(N-1)/256,0,N-1).astype(int),np.clip((c[:,0]+128)*(N-1)/256,0,N-1).astype(int)),1); h=nd.gaussian_filter(h,1.6); p=h[h>.02*h.max()]; x=np.log1p(h/np.median(p)); return np.clip(x/np.percentile(x[x>.05],99.5),0,1)
im=lambda a:Image.fromarray((np.clip(a,0,1)*255).astype("u1")).convert("RGB").resize((Z,Z),1)
def sheet(n,out):
    U,Q,k=load(n); Q=Q+(256-np.ptp(Q,axis=0))/2; d=cKDTree(Q).query(Q[np.random.default_rng(0).choice(len(Q),min(5000,len(Q)),replace=False)],7)[0][:,6]; r=int(np.clip(np.ceil(np.median(d)*.9),2,5))
    W=Image.new("RGB",(3*(Z+12),3*(Z+34)+34),(24,24,26)); dr=ImageDraw.Draw(W); dr.text((8,6),"%s   "%n.upper().replace("-"," ")+{"hull":"across, up, and time as depth (first frame nearest).","fend":"red = across, green = down, blue = depth (dark is near)."}.get(n,"red = across, green = up, blue = depth.")+"  Color: dark red is nearest, blue is farthest.  Bottom row: X-rays",fill="white",font=F(17))
    T=[]
    for l,c in CAM.items(): a,_=lit(nearest(Q,c,r)); T.append((l,a))
    for l,c in (("X-RAY, front to back","FRONT (from blue 0)"),("X-RAY, side to side","RIGHT SIDE"),("X-RAY, top to bottom","TOP (from green 255)")): T.append((l,xray(U,Q,CAM[c])))
    for i,(l,a) in enumerate(T): x,y=6+i%3*(Z+12),34+i//3*(Z+34); dr.text((x+2,y+5),l,fill=(230,230,230),font=F(16)); W.paste(im(a),(x,y+28))
    W.save(out+"/%s-six-sides.png"%n); print(n,"points",len(U),"hole filling radius",r)
if __name__=="__main__":
    for n in sys.argv[2:] or S: sheet(n,sys.argv[1])
