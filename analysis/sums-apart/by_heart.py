"""Does the network learn CULLET by heart?   PY -B by_heart.py WORK > by_heart.txt   (after practice.py)"""
import sys
from plant import *
W=sys.argv[1];A,B="cullet","yti";al,x,ta,tb,d=planted(W,A,B);L=library(W,A,B);net=Net();net.load_state_dict(torch.load(f"{W}/w-{A}+{B}.pt"));net.eval()
def g(s,b): q=store(a*(s+b),W,"dg")[0];t,u=truth(s),truth(b);return "%.3f %.3f %d"%score(choices(q,say(net,q),t,u))
n=S*20;full=load(W,A);b=load(W,B)[5*S:5*S+n];l=L[5][5*S:5*S+n]
for nm,s in (("train",al[5*S:5*S+n]),("test",full[57*S:57*S+n])): print(nm,"+lib",g(s,l),"  +yti",g(s,b),"  -yti",g(s,-b))
for i in range(0,140,10):
    s=full[i*S:(i+10)*S];P=np.abs(np.fft.rfft(s-s.mean()))**2;t=truth(s);print(i,"up %.2f"%(t>0).mean(),"chg %.0f"%((np.diff(t[t!=0])!=0).sum()/10),"peak %.1f"%(P.argmax()/10),end=" | ")
