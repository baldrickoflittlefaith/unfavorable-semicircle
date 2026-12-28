"BROTHER's two kinds of dotted area. python -B analysis/sn-dithering/regions.py"
from load import *
from family import sm
from explore import lag
from PIL import Image
from scipy.ndimage import uniform_filter
d=S["BROTHER"];r,b=d["red"],d["b0"];dot=r==19;f=lambda x:uniform_filter(x.astype(float),7,mode="constant")
def share(b):
    same=dot==b;n=f(np.ones(r.shape));a=f(same)/n;mix=(f(dot)/n>.25)&(f(dot)/n<.75)&(f(r==29)==0);return a,mix
a,mix=share(b);rng=np.random.default_rng(8)
g=lambda a,mix:((a[mix]>=.9).mean(),(a[mix]<=.1).mean())
Z=[g(*share(np.roll(b,tuple(rng.integers(12,88,2)),(0,1)))) for _ in range(200)]
print(f"7 x 7 windows that are 25 to 75% dots: {mix.sum()}; the two agree in 90%+ of the window: {g(a,mix)[0]:.3f}; in 10% or less: {g(a,mix)[1]:.3f}; blue slid, highest of 200: {max(z[0] for z in Z):.3f}, {max(z[1] for z in Z):.3f}")
W=np.full(r.shape,60,np.uint8)
for n,m in (("TOGETHER",mix&(a>=.9)),("APART",mix&(a<=.1))):
    print(f"{n}: {m.sum()} pixels, red 128 in {dot[m].mean():.3f}; exceptions {((dot==b)!=(n=='TOGETHER'))[m].mean():.3f}")
    for k,q in (("red 255, blue 0",~dot&b),("red 255, blue over 0",~dot&~b),("red 128, blue 0",dot&b),("red 128, blue over 0",dot&~b)):
        q=q&m;print(f"    {k}: {q.sum()} | green certain at 128: {(d['G'][q]==19).sum()}, certain above 128: {(d['GL'][q]>19).sum()}, certain at another value: {((d['G'][q]>=0)&(d['G'][q]!=19)).sum()}")
    W[m]=235 if n=="TOGETHER" else 150
Image.fromarray(np.clip(a*255,0,255).astype(np.uint8)).resize((500,500),0).save("analysis/sn-dithering/fig-brother-together-or-apart.png")
print("mix windows by agreement, tenths:",np.histogram(a[mix],bins=10,range=(0,1))[0])
for n in ("RATE","BELT"):
    d=S[n];M={"red 0":d["red"]==0,"green 0":d["g0"],"blue 0":d["b0"]};K=list(M);s={k:np.clip(sm(M[k],4.),0,1) for k in K}
    print(n,"; ".join(f"{i} and {j}: {(M[i]&M[j]).sum()} pixels, {(s[i]*s[j]).sum():.0f} if independent" for i,j in ((K[0],K[1]),(K[0],K[2]),(K[1],K[2]))))
