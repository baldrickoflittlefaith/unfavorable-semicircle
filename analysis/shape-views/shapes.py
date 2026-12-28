# Loads each shape as points: red = across, green = up, blue = depth.  Run everything from the project folder.
import subprocess,glob,numpy as np
V="viewer/composites/"; rd=lambda p:np.fromfile(p,np.uint8).reshape(-1,3).astype(float)
def distinct(P): P=P[P.max(1)>6]; return np.unique(P.round(3),axis=0)
def hull():
    f=glob.glob("one-offs/second-channel/*HULL-td2T8X1V8P4.webm")[0]; n=50
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-f","rawvideo","-pix_fmt","gray","-"],capture_output=True,check=True).stdout,np.uint8).reshape(-1,n,n)
    h=np.bincount(a.ravel(),minlength=256)/a.size; w=np.cumsum(h); m=np.cumsum(h*np.arange(256)); v=(m[-1]*w-m)**2/np.maximum(w*(1-w),1e-9); t=int(v[:-1].argmax()); B=a>t
    return B,t
def hull_points():
    """points on the skin of the stacked frames: across, up, frame number; every side stretched to 256"""
    B,t=hull(); k=np.stack([256/B.shape[2],256/B.shape[1],256/B.shape[0]]); out=[]; rng=np.random.default_rng(0)
    Z=np.pad(B,1)
    for ax,(dz,dy,dx) in enumerate(((1,0,0),(0,1,0),(0,0,1))):
        d=Z!=np.roll(Z,-1,axis=ax); z,y,x=np.nonzero(d); c=np.stack([x-1.,y-1.,z-1.],1)+.5; a=2-ax; c[:,a]+=.5
        reps=6 if ax==0 else 2; c=np.repeat(c,reps,0); j=rng.uniform(-.5,.5,c.shape); j[:,a]=0; out.append(c+j)
    P=np.concatenate(out); P[:,1]=B.shape[1]-P[:,1]; return P*k
def panel(name,w,x0,x1,y0,y1,cut=None):
    a=rd(V+"one-offs/%s.rgb"%name); a=a[:len(a)//w*w].reshape(-1,w,3).copy()
    if cut: a[cut[2]:cut[3],cut[0]:cut[1]]=0
    return a[y0:y1,x0:x1].reshape(-1,3)
S={
 "dual":lambda:np.array(__import__("PIL.Image",fromlist=["x"]).open("analysis/pictures-study/gallery/dual-769x769.png").convert("RGB")).reshape(-1,3).astype(float),
 "locus-piece":lambda:np.load("analysis/ramps/work/locus1.npy"),
 "fend":lambda:np.load("analysis/ramps/work/fend.npy")[29404:]*[1,-1,1]+[0,255,0],   # green runs downwards in FEND
 "breadth":lambda:np.concatenate([rd(V+"series/breadth-%d.rgb"%i) for i in(0,1)]),
 "hull":hull_points,
 "jalvinsach":lambda:rd(V+"one-offs/jalvinsach.rgb"),
 "diagonal":lambda:rd(V+"one-offs/diagonal.rgb"),
 "golden-top-left":lambda:panel("golden",769,0,384,0,384),
 "golden-top-right":lambda:panel("golden",769,384,769,0,384),
 "golden-bottom-left":lambda:panel("golden",769,0,384,384,673),
 "golden-bottom-right":lambda:panel("golden",769,384,769,384,673),
 "golden-band":lambda:panel("golden",769,0,769,673,769),
 "harvest-top-left":lambda:panel("harvest",750,0,400,1,321,(34,165,36,140)),
 "harvest-top-right":lambda:panel("harvest",750,401,750,1,321),
 "harvest-middle":lambda:panel("harvest",750,0,750,325,628),
 "harvest-bottom-band":lambda:panel("harvest",750,0,750,629,700),
 "harvest-flag":lambda:panel("harvest",750,36,162,39,137),
 "root":lambda:(lambda a:a[a.max(1)>40])(rd(V+"one-offs/root.rgb")),   # without its black frames
}
def load(n):
    """different points, and the same scaled so the longest side is 256, and the scale"""
    P=S[n](); U=P if n=="hull" else distinct(P); lo,hi=U.min(0),U.max(0); k=256/(hi-lo).max(); return U,(U-lo)*k,k
