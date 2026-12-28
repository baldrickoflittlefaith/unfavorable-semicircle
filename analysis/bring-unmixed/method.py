"""The method: which mix, which turn; how many of the middle steps the mix explains. Used by halfB.py and controls.py"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from lib import *
COR=np.array([[i&1,i>>1&1,i>>2&1] for i in range(8)])*255.; GREY=np.isin(np.arange(8),(0,7))
def rates(x,c):
    "single channel values of pixels and turned pixels -> share moved towards the middle for P,C = 00 01 10 11, and counts"
    lo=x<85; hi=x>170; ml=lo&(x>30); mh=hi&(x<225); cd,cb=c<60,c>195; r=[]
    for p,m in ((lo,ml),(hi,mh)):
        for q in (cd,cb): r.append((float((m&q).sum()/max(1,(p&q).sum())),int((m&q).sum()),int((p&q).sum())))
    return r
def name(x,c):
    r=[a[0] for a in rates(x,c)]; up=[r[0]>=.05 and r[0]>=2.5*r[1], r[1]>=.05 and r[1]>=2.5*r[0], r[2]>=.05 and r[2]>=2.5*r[3], r[3]>=.05 and r[3]>=2.5*r[2]]; k="".join(str(int(u)) for u in up)
    return {"0110":"average","0100":"lighter","0010":"darker","0101":"difference","0001":"subtract","0000":"no steps"}.get(k,"other "+k)
def call(a,ch=None):
    "a: n x 4 x 3 with every pixel as first. Mix named for the turn with the larger contrast between the turned pixels"
    out=[]
    for t in (1,3):
        x,c=(a[:,0],a[:,t]) if ch is None else (a[:,0,ch],a[:,t,ch]); r=[q[0] for q in rates(x.ravel(),c.ravel())]; out.append((abs(r[1]-r[0])+abs(r[2]-r[3]),t,name(x.ravel(),c.ravel())))
    return max(out)[2] if max(out)[2]=="no steps" else max(out)[2]+(" 1" if max(out)[1]==1 else " 3")
def explained(X,C,wg,wc,tol=25):
    "of the pixels with a middle step: share met within tol in each channel by w P + (1 - w) C with a P of 8 corner colours; w = wg for grey P, wc for coloured P. Returns told, and per pixel index of P or -1"
    w=np.where(GREY,wg,wc); M=w[None,:,None]*COR[None]+(1-w)[None,:,None]*C[:,None]; d=abs(X[:,None]-M).max(2); j=d.argmin(1); ok=d[np.arange(len(X)),j]<tol; midd=((X>30)&(X<225)).any(1); return midd,np.where(ok&midd,j,-1)
def all4(O): return np.concatenate([np.roll(O,-j,1) for j in range(4)])
