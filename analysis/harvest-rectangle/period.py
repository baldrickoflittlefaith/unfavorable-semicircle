"Do the colours of HARVEST's striped rectangle change every 3, 4 or 6 pixels? python3 -B analysis/harvest-rectangle/period.py"
import numpy as np
h=np.fromfile("viewer/composites/one-offs/harvest.rgb",np.uint8).reshape(700,750,3).astype(float)[:,np.arange(750)%15!=8]
g=np.random.default_rng(1)
def score(d):
    n=d.shape[1]; x=np.arange(n); d=(d-d.mean(1,keepdims=True))/(d.std(1,keepdims=True)+1e-9)
    f=np.arange(.12,.5,1/(2*n)); W=np.exp(-2j*np.pi*np.outer(x,f)); p=(np.abs(d@W)**2).sum(0)/np.median((np.abs(d@W)**2).sum(0))
    return [p[np.abs(f-1/k)<=.6/(2*n)].max() for k in (3,4,6)],f[p.argmax()],p.max()
def run(name,a):
    d=np.minimum(np.abs(np.diff(a,axis=1)).sum(2),12); s,f,m=score(d); t=np.array([score(g.permuted(d,axis=1))[0] for _ in range(1000)])
    print("%-34s periods 3, 4, 6: %s | random at most %s | highest at period %.2f (%.2f) | share of pixels that change by over 2: %.2f"%(name,np.round(s,2),np.round(t.max(0),2),1/f,m,(d>2).mean()))
run("rectangle",h[39:139,35:153]); 
for k,a in (("rectangle, upper half",h[39:89,35:153]),("rectangle, lower half",h[89:139,35:153])): run(k,a)
run("dark bands, columns 35 to 152",h[630:700,35:153]); run("dark bands, all",h[630:700])
run("bottom panel, columns 35 to 152",h[400:500,35:153])
np.save("/tmp/ufsc-rect.npy",h[39:139,35:153]) if 0 else None
a=h[39:139,35:153]; b=a.reshape(-1,3); print("lowest channel / highest: %.3f +- %.3f"%((b.min(1)/b.max(1)).mean(),(b.min(1)/b.max(1)).std()))
print("spread inside a row %.2f, of the row means %.1f"%(a.std(1).mean(),a.mean(1).std(0).mean()))
u=a.reshape(100,118,3); print("likeness of the wave inside neighbouring rows, middle of 99: %.2f"%np.median([np.corrcoef(u[i].mean(1),u[i+1].mean(1))[0,1] for i in range(99)]))
for r in (0,30,60,75,95): print(39+r," ".join("%d,%d,%d"%tuple(x) for x in a[r,:36].astype(int)))
