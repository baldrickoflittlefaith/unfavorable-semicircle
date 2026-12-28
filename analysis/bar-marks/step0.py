"""Step 0: which pixels of a line are linked?   PY -B analysis/bar-marks/step0.py WORK > analysis/bar-marks/step0.txt"""
import sys; sys.path.insert(0,"analysis/bar-marks"); from common import *; W=sys.argv[1]
for n in("brother","rate","belt"):
    y=np.load(f"{W}/{n}.y.npy",mmap_mode="r"); s=strip(y); i=full(s); f=s[i]; e=coarse(y[i]); print(f"\n{n}: {len(i)} lines; error of the bars, levels 10, 50, 90%:",np.percentile(e,[10,50,90]).round(1).tolist())
    for r in(2,3):
        c=np.corrcoef(f[:,r,:20].T); print(f"  row {37+r}: correlation of pixel x with x+1, x = 0 to 18:"," ".join(f"{c[x,x+1]:+.2f}" for x in range(19)),"\n                                   x+2:"," ".join(f"{c[x,x+2]:+.2f}" for x in range(18)),"\n                                   x+4:"," ".join(f"{c[x,x+4]:+.2f}" for x in range(16)))
    c=cells(f); a=near(c,groups(c,K)); print("  neighbouring cells p, p+1, p = 0 to 8:",[round(phi(a[:,p],a[:,p+1],K)) for p in range(9)],"\n  two apart, p = 0 to 7:",[round(phi(a[:,p],a[:,p+2],K)) for p in range(8)])
    h=np.histogram(f[:,2,4:16],bins=np.arange(90,261,10))[0]; print("  levels of row 39 from 90, steps of 10:",(h/h.sum()).round(3).tolist()); h=np.histogram(f[:,3,4:16],bins=np.arange(90,261,10))[0]; print("  row 40:",(h/h.sum()).round(3).tolist(),flush=True)
