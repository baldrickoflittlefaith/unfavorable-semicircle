"""4, second part: which thumps follow each other at the section's step. python thumps2.py WORK > thumps2.txt   (after thumps.py; edits: the backwards template is nearly the same as the forwards one, so it is no control)
Luck instead: the same template with its two thumps 0.35 and 0.65 s apart. Chains = scores over 0.85 that follow each other at whole steps of 5.5696 s, 0.06 s either way, at most 3 steps missing."""
import sys,numpy as np; from scipy.signal import find_peaks; from thumps import E,m,slide,R
P=5.5696
def ch(s,name,show=False):
    p,_=find_peaks(s,height=.85,distance=1000); t=p/R+.8; h=s[p]; used=np.zeros(len(t),bool); C=[]
    for i in range(len(t)):
        if used[i]: continue
        c=[i]; 
        while True:
            for k in (1,2,3,4):
                j=np.flatnonzero((abs(t-t[c[-1]]-k*P)<.06)&~used)
                if len(j): c.append(j[h[j].argmax()]); break
            else: break
        if len(c)>=4: used[c]=True; C.append(c)
    print("%s: %d over 0.85, %d of them in %d chains of 4 or more, longest %d"%(name,len(t),used.sum(),len(C),max(map(len,C),default=0)))
    if show:
        for c in C: k=np.round((t[c]-t[c[0]])/P); q=np.polyfit(k,t[c],1); print("  %9.2f to %9.2f s, %3d thumps of %3d, every %.4f s, scatter %.3f s"%(t[c[0]],t[c[-1]],len(c),k[-1]+1,q[0],(t[c]-np.polyval(q,k)).std()))
    return C
f=slide(m); ch(f,"real gap, 0.50 s",True); one=np.hanning(160)
for g in (.35,.5,.65):
    tp=np.zeros(1200); 
    for c in (300+500-int(g*1000),800): tp[c-80:c+80]+=one
    ch(slide(tp),"plain double bump %.2f s apart"%g)
