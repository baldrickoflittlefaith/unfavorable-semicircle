"""Step 1: plain facts measured on LOCK's own cube, ball and star, one pixel a buzz, mirrored back, and the same on Doom 3's files.
  python3 -B analysis/lock-icons/facts.py LOCK.f32 DOOM3FOLDER > analysis/lock-icons/facts.txt"""
import sys; sys.path.insert(0,"analysis/lock-icons")
from bytesearch import *
from scipy.ndimage import uniform_filter
x=load(sys.argv[1]); D=sys.argv[2]; c=np.r_[0,np.cumsum(x)]; T0=2.6408; PER=32.69783; exe=5836800
def lock(p,H,W,b):
    P=(W*b+3)//4*4; n=H*P; st=T0*R+(exe-p-n)*PER; e=st+np.arange(n+1)*PER; v=(np.diff(np.interp(e,np.arange(len(c)),c))/PER).reshape(H,P)[:,P-W*b:].reshape(H,W,b); return v[:,::-1].mean(2) if b==3 else v[:,::-1,1:].mean(2)
g=lambda f:np.asarray(Image.open(D+"/"+f).convert("L")).astype(float)
def line(a,rows,x0,x1,half=4):
    """brightest thin line near the straight path from x0 to x1: fitted slope"""
    X=[];Y=[]
    a=a-uniform_filter(a,(1,9))
    for i,r in enumerate(rows):
        m=x0+(x1-x0)*i/(len(rows)-1); l=int(max(0,m-half)); h=int(min(a.shape[1],m+half+1)); X.append(l+int(a[r,l:h].argmax())); Y.append(r)
    X=np.array(X,float);Y=np.array(Y,float)
    for _ in range(4): k=np.polyfit(Y,X,1); e=abs(X-np.polyval(k,Y)); X,Y=X[e<=max(1,np.median(e)*2)],Y[e<=max(1,np.median(e)*2)]
    return k,len(X)
for n,a in (("LOCK",lock(5182104+40,190,190,3)),("ccrgb.bmp",g("ccrgb.bmp"))):
    # paths judged by eye from the published drawing: meeting point (about column 102, row 109), ends at the top, lower left and lower right
    k1,m1=line(a,range(15,104),102,102); k2,m2=line(a,range(112,146),98,26); k3,m3=line(a,range(112,146),107,178)
    an=lambda k,up:np.degrees(np.arctan2(1,abs(k[0])))
    y=(k2[1]-k3[1])/(k3[0]-k2[0]); print(f"cube, {n}: upright line at column {np.polyval(k1,60):.1f}, leaning {np.degrees(np.arctan(k1[0])):+.1f} degrees; lower left {an(k2,0):.1f} and lower right {an(k3,0):.1f} degrees below level; those two meet at column {np.polyval(k2,y):.1f}, row {y:.1f}; rows used {m1} {m2} {m3}")
for n,a in (("LOCK",lock(5059856+40,201,202,3)),("cchsb.bmp",g("cchsb.bmp"))):
    yy,xx=np.mgrid[:201,:202]; r=np.hypot(xx-100.5,yy-100); th=np.arctan2(100-yy,xx-100.5); m=(r>70)&(r<98); s=[a[m&(np.degrees(th)%360//45==k)].mean() for k in range(8)]; s=(np.array(s)-np.mean(s))/np.std(s); print(f"ball, {n}: mean brightness near the rim in eighths, anticlockwise from the right:",np.round(s,1),"; brightest eighth starts at",45*int(np.argmax(s)),"degrees")
ic=Image.open(D+"/doom.ico"); ic.size=(48,48); f=np.asarray(ic.convert("RGB")).astype(float).mean(2)
st=[lock(p+40,48,48,4) for p in (5428200,5359248,5028560)]; z=lambda a:(a-a.mean())/a.std()
print("star: likeness of the three copies in LOCK to each other",[round(float((z(st[i])*z(st[j])).mean()),2) for i,j in ((0,1),(0,2),(1,2))])
avg=sum(map(z,st[:3]))/3
for n,a in (("LOCK, three copies averaged",avg),("doom.ico",f)):
    yy,xx=np.mgrid[:48,:48]; r=np.hypot(xx-23.5,yy-23.5); prof=np.array([a[(r>=k)&(r<k+1)].mean() for k in range(24)]); k=int(prof[17:].argmax())+17; half=(prof[k]+prof[12:18].mean())/2; w=int((prof[17:]>half).sum())
    ang=np.degrees(np.arctan2(23.5-yy,xx-23.5)); m=(r>12)&(r<18.5); s={d:round(float(a[m&(abs((ang-d+180)%360-180)<9)].mean()),2) for d in (-90,-18,54,126,198)}; o={d:round(float(a[m&(abs((ang-d+180)%360-180)<9)].mean()),2) for d in (90,18,-54,-126,162)}
    print(f"star, {n}: ring brightest {k} to {k+1} pixels from the middle, about {w} pixels thick; five points straight down {np.mean(list(s.values())):.2f}, straight up {np.mean(list(o.values())):.2f}; likeness to doom.ico {float((z(a)*z(f)).mean()):.2f}, turned over {float((z(a)[::-1]*z(f)).mean()):.2f}")
