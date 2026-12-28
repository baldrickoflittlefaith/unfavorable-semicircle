"""C and D of CHECKS.txt: the picture test used for the Hearthstone icon, on the cube, ball and star. One pixel is the highest point of the sound in one buzz.
Every picture is scaled to size and tried four ways round, in red, green and blue, up to 6 rows up or down and at every sideways shift. Minus is a negative.
  python3 -B analysis/lock-icons/compare.py LOCK.f32 DOOM3FOLDER POOLFOLDER... > analysis/lock-icons/compare.txt"""
import sys,os,glob; sys.path.insert(0,"analysis/lock-icons")
from bytesearch import *
from PIL import ImageDraw
x=load(sys.argv[1]); D=sys.argv[2]; step=lambda a:np.diff(a,axis=1,append=a[:,:1])
def z(a): a=a-a.mean(); return a/max(1e-9,np.sqrt((a**2).sum()))
def draw(t,rows,W,row):
    e=t*R+np.arange(rows*W*8+1)*row/W/8; c=np.r_[0,np.cumsum(x)]; return (np.diff(np.interp(e,np.arange(len(c)),c))*W*8/row).reshape(rows,W,8).max(2)
def piece(p): p=step(p); m=np.percentile(abs(p),98); return p.clip(-m,m)
P={"cube":(piece(draw(374.56,190,190,572*PER)),190,190),"ball":(piece(draw(448.62,201,202,608*PER)),202,201),"star":(piece(draw(274.41+4*48*4.5*PER/R,48,48,192*PER)),48,48)}
i=x[64:64+264*256*128].reshape(-1,128).max(1).reshape(264,256); P["Hearthstone icon"]=(piece(i[2:258]),256,256); P["Hearthstone icon, clear part"]=(piece(i[52:140]),256,256)
ways={"as it is":lambda p:p,"mirrored":lambda p:p[:,::-1],"upside down":lambda p:p[::-1],"half turn":lambda p:p[::-1,::-1]}
def score(k,im):
    p,W,H=P[k]; a=np.asarray(im.convert("RGB").resize((W,H),Image.LANCZOS)).astype(float); best=(0,)
    part=len(p)<H-6; cut=0 if part else 6; q=p if part else p[6:-6]; t=np.fft.rfft(z(q),axis=1).conj()
    for n,f in ways.items():
        for c in range(3):
            s=step(f(a)[...,c])
            for y in range(H-len(q)+1):
                v=np.fft.irfft((np.fft.rfft(z(s[y:y+len(q)]),axis=1)*t).sum(0),W); j=int(abs(v).argmax())
                if abs(v[j])>abs(best[0]): best=(round(float(v[j]),3),n,"RGB"[c],y-cut,j)
    return best
def shape(kind):
    im=Image.new("RGB",(400,400),(192,)*3); d=ImageDraw.Draw(im); h=[(200,2),(372,101),(372,299),(200,398),(28,299),(28,101)]
    if kind=="disc": d.ellipse((2,2,398,398),fill=(255,)*3)
    if kind=="ring": d.ellipse((2,2,398,398),outline=(255,)*3,width=16)
    if kind=="hexagon": d.polygon(h,fill=(80,)*3)
    if kind=="wire cube": d.polygon(h,outline=(0,0,0),width=6); [d.line([(200,200),h[j]],fill=(0,0,0),width=6) for j in (0,2,4)]
    return im
cand={"ccrgb.bmp":Image.open(D+"/ccrgb.bmp"),"cchsb.bmp":Image.open(D+"/cchsb.bmp")}; ic=Image.open(D+"/doom.ico"); ic.size=(48,48); cand["doom.ico"]=ic.convert("RGBA"); 
cand["Hearthstone"]=Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png")
pool={k:shape(k) for k in ("disc","ring","hexagon","wire cube")}; n=0
files=sorted(f for d in sys.argv[3:] for e in ("png","jpg","bmp","ico") for f in glob.glob(d+"/**/*."+e,recursive=True) if not any(w in f.lower() for w in ("hearth","audio_comp","lock","doom.ico","cchsb","ccrgb")))
seen=set()
for f in files:
    b=os.path.realpath(f)
    if b in seen or os.path.getsize(b)>3e6: continue
    seen.add(b)
    try: im=Image.open(b); im.load()
    except Exception: continue
    if min(im.size)<24: continue
    im.thumbnail((300,300)); pool[os.path.basename(f)+f" #{len(pool)}"]=im.convert("RGBA").convert("RGB")
print(len(pool),"unrelated pictures, 4 of them plain shapes; each compared 12 ways (4 ways round, 3 colours) at every shift, with every LOCK picture")
for k in P:
    print("==",k); 
    for m,im in cand.items(): print(f"   {m:14s}",*score(k,im))
    for m in list(pool)[:4]: print(f"   plain {m:10s}",*score(k,pool[m]))
    r=sorted(((abs(score(k,im)[0]),m) for m,im in pool.items()),reverse=True); print("   best unrelated:",r[:4],"middle",r[len(r)//2][0],flush=True)
