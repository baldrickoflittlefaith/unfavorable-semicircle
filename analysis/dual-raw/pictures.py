# DUAL's still pictures from its raw colours, at true proportions.   usage: python pictures.py OUTDIR
import sys; sys.path[:0]=["analysis/dual-raw","analysis/shape-views"]
from rawdual import *
import matplotlib; from PIL import ImageDraw,ImageFont; from matplotlib import font_manager as fm; from scipy import ndimage as nd
from depths import first
O=sys.argv[1]; FT=lambda s:ImageFont.truetype(fm.findfont("DejaVu Sans"),s); W0=lambda a:a[1:245,2:246]      # window: red 2-245, green 11-254
F=first(); U0=U.copy(); U[:,2]=124-U[:,2]; Bk=first(); U[:]=U0       # Bk: depth from behind, 1 = farthest back
def draw(H):
    """as dual-layers/face.py: lit from the top left, and coloured by height. True slopes"""
    b=~np.isnan(H); s=-nd.gaussian_filter(np.where(b,H,0.),1.)/np.maximum(nd.gaussian_filter(b*1.,1.),.01); gy,gx=np.gradient(s); N=1/np.sqrt(1+.05*(gx**2+gy**2)); lit=np.clip(N*(.62-.16*gx-.16*gy)+.25*N,.05,1.2)
    h=np.where(b,(H-1)/122,0); g=np.where(b,np.clip(lit*((1-h)*.85+.15),0,1),0.)[...,None]; col=matplotlib.colormaps["turbo"](np.where(b,1-h,0))[...,:3]*b[...,None]*np.clip(.45+.65*lit,0,1)[...,None]
    return Image.fromarray((np.concatenate([W0(np.repeat(g,3,2)),W0(col)],1)*255).clip(0,255).astype("u1")).resize((1400,700),Image.BICUBIC)
draw(F).save(O+"/face-front-raw.png"); draw(Bk).save(O+"/face-back-raw.png")
# --- flat drawing, as dual-layers/flat.py, with its depths sent through the blue rule
b=~np.isnan(F); H=np.where(b,F,140.); e=[0,b_(11),b_(40),b_(100),b_(150),b_(200),130,150]; g=[255,228,185,140,100,60,0]; S=6
big=np.kron(H,np.ones((S,S))); big=nd.median_filter(big,9); lab=np.digitize(big,e)-1; im=nd.gaussian_filter(np.array(g)[lab].astype(float),3); q=nd.gaussian_filter(big,2.5)
line=np.clip((nd.maximum_filter(q,7)-nd.minimum_filter(q,7)-9/K[2])/(12/K[2]),0,1); f=nd.gaussian_filter((big<b_(11))*1.,5); line=np.maximum(line,np.clip((nd.maximum_filter(f,5)-nd.minimum_filter(f,5)-.12)*6,0,.85)*(nd.gaussian_filter(big,3)<b_(34)))
c=slice(S,245*S),slice(2*S,246*S); A,C1=(im*(1-line))[c],(255*(1-line))[c]; n=A.shape[0]; W=Image.new("L",(2*n+20,2*n+20),90)
for j,x in enumerate((A,C1)): i=Image.fromarray(x.clip(0,255).astype("u1")); W.paste(i,(j*(n+20),0)); W.paste(i.transpose(0),(j*(n+20),n+20))
W.resize((1546,1546),1).save(O+"/drawing-both-ways-raw.png")
# --- slices of 4 levels
W=Image.new("RGB",(8*250,4*268)); d=ImageDraw.Draw(W)
for k in range(31):
    q=U[(U[:,2]>=1+4*k)&(U[:,2]<5+4*k)]; m=np.zeros((256,256),bool); m[255-q[:,1],q[:,0]]=1; W.paste(Image.fromarray((W0(nd.binary_dilation(m,iterations=2))*255).astype("u1")),((k%8)*250,(k//8)*268+20)); d.text(((k%8)*250+4,(k//8)*268+2),"blue %d-%d"%(1+4*k,min(4+4*k,123)),fill="#ff0",font=FT(14))
W.save(O+"/slices-blue-raw.png")
# --- cuts through the nose, true proportions, front at the top
z=6; W=Image.new("RGB",(2*(244*z//2+20)+20,124*z//2+40),(24,24,26)); d=ImageDraw.Draw(W); s2=z//2
for j,(ax,at,l) in enumerate(((1,131,"Level cut through the nose (green 131)"),(0,134,"Upright cut through the nose (red 134)"))):
    q=U[np.abs(U[:,ax]-at)<=1]; o=1-ax; m=np.zeros((124,256)); np.add.at(m,(q[:,2],q[:,o]),1); w=(m[:, 2:246] if o==0 else m[:,11:255]); a=np.kron(np.clip(w,0,1),np.ones((s2,s2))); W.paste(Image.fromarray((a*255).astype("u1")),(20+j*(244*s2+20),32)); d.text((22+j*(244*s2+20),8),l+", front at the top",fill="white",font=FT(14))
W.save(O+"/nose-cuts-raw.png")
# --- six sides (shape-views/views.py, unchanged)
import views; views.S["dual"]=lambda:P.astype(float); views.sheet("dual",O); import os; os.replace(O+"/dual-six-sides.png",O+"/dual-six-sides-raw.png")
# --- the bare points from six sides, unlabelled and unfilled, for asking again what people see
for i,(a,b,c,sa,sc) in enumerate(((0,1,2,1,-1),(0,1,2,-1,1),(0,2,1,1,1),(0,2,1,1,-1),(1,2,0,1,1),(1,2,0,1,-1)),1):      # across, up, away, mirror across, near end
    q=U-np.array([124,132,62]); x=128+sa*q[:,a]; y=127-q[:,b]; near=-sc*q[:,c]; near=(near-near.min())/np.ptp(near)
    m=np.zeros((256,256)); np.maximum.at(m,(y.clip(0,255),x.clip(0,255)),.2+.8*near); Image.fromarray((m*245).astype("u1")).resize((768,768),0).save(O+"/bare-view%d-raw.png"%i)
