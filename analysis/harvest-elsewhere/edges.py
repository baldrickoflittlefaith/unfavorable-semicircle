"""The long recording's first moment, and each length, to about 0.03 s: score of the plays against the average in 50 ms windows, step placed where the split into 'same' and 'other' is sharpest. python edges.py plays.tsv > edges.txt"""
from lib import *; import sys; sys.argv=[sys.argv[0],"/dev/null",sys.argv[1]]; exec(open("sameplay.py").read().split("for k,v in AV.items():")[0])
Z=[l.split("\t") for l in open(sys.argv[2]) if l.startswith("long")]; Z=[(float(z[1]),float(z[2])-float(z[1])) for z in Z if float(z[1])>100]; b=BA["long"]; h=int(.05*S)
def score(st,a,n):
    r,t=raw(st+a,int(n*S)); r=band(r); i0=int(round((t-st)*S)); g=np.zeros(len(r)); lo=max(0,-i0); q=b[max(0,i0):i0+len(r)]; g[lo:lo+len(q)]=q[:len(r)-lo]; m=len(r)//(h//5)-5; return np.array([(r[i*(h//5):i*(h//5)+h]@g[i*(h//5):i*(h//5)+h])/np.sqrt((r[i*(h//5):i*(h//5)+h]**2).sum()*(g[i*(h//5):i*(h//5)+h]**2).sum()+1e-9) for i in range(m)]),r
def step(s,sgn): c=np.cumsum(s-s.mean())*sgn; k=int(c.argmin()); return k
o=[]
for st,_ in Z: s,_r=score(st,1.5,3); k=step(s,1); o.append(1.5+k*.01+.025); 
s=np.mean([score(st,1.5,3)[0] for st,_ in Z],0); on=1.5+step(s,1)*.01+.025; print("# first moment of the long recording: %.2f s after the average's zero (30 plays: %s)"%(on," ".join("%.2f"%u for u in o)))
n=len(Z)//2; print("play\tstart\tlength first series\tlength second series")
for i in range(n):
    L=[]
    for st,l in (Z[i],Z[i+n]): s,_r=score(st,l-1.5,3); L.append(l-1.5+(step(s,-1)+1)*.01+.025-on)
    print("%d\t%.3f\t%.2f\t%.2f\t%.3f"%(i+1,Z[i][0]+on,*L,Z[i+n][0]+on))
