"""L of CHECKS.txt. Use: python3 rgba.py FORM2.npy OUTFOLDER (numpy and Pillow)"""
import sys,numpy as np; from PIL import Image
x=np.load(sys.argv[1])[0].astype(float); S=44100; W=sys.argv[2]
def row(a,n,w): z=x[a:a+n//w*w].reshape(-1,w); z=z-z.mean(1,keepdims=True); return (z[1:]*z[:-1]).sum(1)/np.sqrt((z[1:]**2).sum(1)*(z[:-1]**2).sum(1)+1e-9)
print("likeness of neighbouring rows, by 0.5 s, at 512, 1,024, 2,048 samples"); 
for t in np.arange(34,70,.5): print("  %.1f"%t,*["%.2f"%np.median(row(int(t*S),S//2,w)) for w in (512,1024,2048)])
def pic(a,w,h): z=x[a:a+4*w*h].reshape(h,4*w); z=z-z.mean(1,keepdims=True); return z.reshape(h,w,4).mean(2)
def half(p): return p.reshape(p.shape[0]//2,2,p.shape[1]//2,2).mean((1,3))
def smooth(p):
    k=np.array([1,2,3,2,1])/9; p=np.apply_along_axis(np.convolve,0,p,k,"same"); return np.apply_along_axis(np.convolve,1,p,k,"same")
def r(a,b): a=a-a.mean();b=b-b.mean(); return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()))
d=[]                                                                                                   # start of the large picture: the place where the rows begin to agree and stop agreeing, 512 rows apart
z=x[int(43*S):int(69.5*S)]; q=np.array([row(z_,2048*8,2048).mean() if False else 0 for z_ in ()])
def follow(name,L0,w):
    """small copy of w x w points against the large picture made smaller, over all starts of the small copy from 2 rows before to 2 rows after the predicted one, same start for the large picture"""
    big=pic(L0,512,512)
    while big.shape[0]>w: big=half(big)
    big=smooth(big); pre=L0-sum(4*k*k for k in (256,128,64,32) if k>=w); out=[]
    for o in range(-8*w,8*w+1,4): out.append((r(smooth(pic(pre+o,w,w)),big),o))
    m=max(out); s=smooth(pic(pre+m[1],w,w)); print(f"  {name}: {w} x {w}, start predicted {pre/S:.3f} s, best {m[0]:.2f} at {m[1]:+d} samples; upside down {r(s[::-1],big):.2f}, mirrored {r(s[:,::-1],big):.2f}, moved a quarter down {r(np.roll(s,w//4,0),big):.2f}, a quarter sideways {r(np.roll(s,w//4,1),big):.2f}; the same with a stretch 60 s later {r(smooth(pic(pre+60*S,w,w)),big):.2f}")
    return pre+m[1]
edge=[(row(int(t),2048*6,2048).mean()-row(int(t)-2048*6,2048*6,2048).mean(),t) for t in np.arange(43.5*S,45*S,256)]; L0=int(max(edge)[1]); print("the rows of 2,048 begin near %.3f s"%(L0/S))
print("smaller copies before it (start of the large picture tried in steps of 1/4 row, best taken)")
best=max((r(smooth(pic(a-4*256*256,256,256)),smooth(half(pic(a,512,512)))),a) for a in range(L0-6*2048,L0+6*2048,512)); print("  large picture starts at %.4f s, ends at %.4f s"%(best[1]/S,best[1]/S+4*512*512/S))
for w in (256,128,64): follow("copy",best[1],w)
g=lambda p:np.uint8(np.clip((p-np.percentile(p,1))/(np.percentile(p,99)-np.percentile(p,1)),0,1)*255)
a=Image.new("L",(1040,512),255); a.paste(Image.fromarray(g(smooth(pic(best[1]-4*256*256,256,256)))).resize((512,512),1),(0,0)); a.paste(Image.fromarray(g(smooth(pic(best[1],512,512)))),(528,0)); a.save(W+"/first-picture.png")
