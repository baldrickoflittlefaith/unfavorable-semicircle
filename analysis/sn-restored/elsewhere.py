"""Is the list sample also in the other soundtracks? Found with one part, scored with the other. python -B elsewhere.py"""
from lib import *; from sample import lay
y=np.load(W/"sample2.npy"); a,b,c,d=(int(q*FS) for q in (.23,.52,.54,.80)); A,B=y[a:b],y[c:d]
for k in BRO:
    for s in (0,1):
        x=np.load(W/f"rest-{k}.npy")[s]; u=lay(A,x); v=lay(B,x); o=[]; w=u.copy()
        for _ in range(212):
            i=int(w.argmax()); j=i+c-a; o.append((float(w[i]),float(v[max(0,j-2):j+3].max(initial=-1)),round((i-a)/FS,2))); w[max(0,i-300):i+300]=-1
        rest=max(q[1] for q in o[12:]); hit=[q for q in o[:12] if q[1]>=.25 and q[1]>rest]; print(k,"LR"[s],"places that pass:",len(hit)," ".join("%.2f s (%.2f, %.2f)"%(q[2],q[0],q[1]) for q in sorted(hit,key=lambda q:q[2])),"| next 200 highest %.2f"%rest)
print("\nlooked at afterwards: places found with the second part (highest eight), score of the first part at the same distance; middle and highest score of the first part at 300 other places")
for k,s in ((0,1),(2,0),(15,1),(45,1),(48,0),(48,1),(1,0),(13,1)):
    x=np.load(W/f"rest-{k}.npy")[s]; u=lay(A,x); v=lay(B,x); w=v.copy(); o=[]
    for n in range(308): i=int(w.argmax()); j=i+a-c; o.append((float(w[i]),float(u[max(0,j-2):j+3].max(initial=-1)),round((i-c)/FS,2))); w[max(0,i-300):i+300]=-1
    print(k,"LR"[s]," ".join("%.2f s (%.2f, %.2f)"%(q[2],q[0],q[1]) for q in o[:8]),"| others %.2f, %.2f"%(np.median([q[1] for q in o[8:]]),max(q[1] for q in o[8:])))
