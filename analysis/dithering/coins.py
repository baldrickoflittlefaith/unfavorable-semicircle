"HARVEST bottom: what is the colour noise made of?"
from neigh import *
a=P["HARVEST bottom"].astype(int); r=np.random.default_rng(4)
names="black blue green cyan red magenta yellow white".split()
t=a.max(2); on=(a>np.maximum(.5*t,24)[...,None]); code=on@np.array([4,2,1])
print("eight colours by brightness of the pixel's row neighbourhood (highest of the 25 pixels along):")
from scipy.ndimage import maximum_filter1d,uniform_filter
hi=maximum_filter1d(t,25,axis=1); lit=uniform_filter((t>40).astype(float),9)>.9
for lo,up in ((60,120),(120,160),(160,200),(200,240),(240,256)):
    q=lit&(hi>=lo)&(hi<up); c=np.bincount(code[q],minlength=8)/max(q.sum(),1); print("  ",lo,up,int(q.sum())," ".join("%s %.3f"%z for z in zip(names,c)))
print("singular values of +1/-1 blocks, inside the big light area:")
for y0,x0 in ((215,275),(130,0),(200,0)):
    b=on[y0:y0+72,x0:x0+72]; print("  block",y0,x0,"lit",(t[y0:y0+72,x0:x0+72]>40).mean())
    for c in range(3):
        m=b[...,c]*2.-1;m-=m.mean();s=np.linalg.svd(m,compute_uv=0)[:4]; n=[np.linalg.svd(r.permutation(m.ravel()).reshape(m.shape),compute_uv=0)[0] for _ in range(200)]
        print("    ","red green blue".split()[c],np.round(s,1),"highest shuffled %.1f"%max(n))
        z=np.linalg.svd(m,full_matrices=False); print("        strongest row part:",np.round(z[0][:16,0]*np.sqrt(72),1),"column part:",np.round(z[2][0,:16]*np.sqrt(72),1))
