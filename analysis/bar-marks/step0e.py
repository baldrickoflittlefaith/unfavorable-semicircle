"""Step 0e: the small far link, by place in the line and by width.   PY -B analysis/bar-marks/step0e.py WORK > analysis/bar-marks/step0e.txt"""
import sys; sys.path.insert(0,"analysis/bar-marks"); from common import *; from make import table; W=sys.argv[1]; T7,S7,sh=table(np.load(W+"/marks.npz"))
def mat(a): return "\n".join("     "+" ".join(f"{phi(a[:,p],a[:,z],7):6.1f}" if z>p else "      " for z in range(10)) for p in range(9))
for n in("brother","belt","rate"):
    y=np.load(f"{W}/{n}.y.npy",mmap_mode="r"); s=strip(y); i=full(s); f=s[i]; w=30-np.argmax((f[:,2:4]>60).any(1)[:,::-1],1); last=f[:,2:4,18:20].mean((1,2)); c=cells(f); a,_,_=shapes(c,T7,S7)
    print(f"\n{n}: {len(i)} lines, width 18/19/20 pixels {[(w==k).sum() for k in(18,19,20)]}; tenth mark dark (under 60) in {(last<60).sum()}; second line begun (rows 42, 43 lit) in {(f[:,5:7,:2]>60).any((1,2)).sum()}"); print("  L between place p (rows 0 to 8) and place z (columns 0 to 9), all lines:"); print(mat(a))
    for t,m in(("tenth mark lit",last>=60),("tenth mark dark",last<60)):
        if m.sum()>300: print(f"  {t}: {m.sum()} lines, L 1 to 7 apart",link(a[m],7).round(1).tolist(),"+-",spread(a[m],7).round(1).tolist())
    m=last>=60; print("  share of each shape by place (tenth mark lit):"); [print("    place",p,(np.bincount(a[m,p],minlength=7)/m.sum()).round(3).tolist()) for p in range(10)]
