"""Two loose ends. (1) Is Doom 3's program also under the Hearthstone icon? Predict the program's sound, take it away, and see how much better the
icon then explains the rest. (2) What is the 'gradient' at 25:20 to 25:50?
  python3 -B analysis/lock-icons/extras.py LOCK.f32 DOOM3FOLDER DOOM3.exe > analysis/lock-icons/extras.txt"""
import sys; sys.path.insert(0,"analysis/lock-icons")
from bytesearch import *
from scipy.linalg import lstsq
x=load(sys.argv[1]); b=np.frombuffer(open(sys.argv[3],"rb").read(),np.uint8).astype(float)[::-1]; w=star_filter(x,sys.argv[2])
E0=3978.68; t0=E0-len(b)*PER/R
s=fftconvolve(up(b-128),w,"same"); ts=t0+(np.arange(len(s))+.5)*PER/2/R
def at(t): return np.interp(t,ts,s)
def corr(a,c): a=np.diff(a);c=np.diff(c);a=a-a.mean();c=c-c.mean(); return float((a*c).sum()/np.sqrt((a**2).sum()*(c**2).sum()))
print("1. likeness of LOCK to the program's predicted sound, best small time shift (within 0.02 s) and the same 5 to 12 s away")
for a in (5,20,35,60,96,130,170,200,230,260,300,400,480,600,800,1000,1200,1400,1600):
    n=int(8*R/16); t=a+(np.arange(n)+.5)*16/R; c=np.r_[0,np.cumsum(x)]; y=np.diff(np.interp(a*R+np.arange(n+1)*16,np.arange(len(c)),c))/16
    r=max((corr(y,at(t+d)),d) for d in np.arange(-.02,.02,.0002)); o=max(abs(corr(y,at(t+d))) for d in np.arange(5,12,.05)); print(f"   {a:5d} s  {r[0]:+.3f} at {r[1]:+.4f} s   elsewhere {o:.3f}")
seg=88*1024; o=50*1024+221; v=icon()[o:o+seg]; st=8+52*1024*32; y=slots(x,st,seg,32); t=(st+(np.arange(2*seg)+.5)*16)/R
def cols(per_channel):
    k=(np.arange(seg)+o)%4; C=[]
    for c in ((1,2,3) if per_channel else (0,)):
        u=up(np.where(k==c,v-128,0) if per_channel else v); C+=[np.roll(u,j) for j in range(-6,8)]
    return np.stack(C,1)
Dm=np.stack([at(t+d*PER/2/R) for d in range(-4,5)],1)
def test(A): A=np.c_[A,np.ones(len(A))]; h=len(y)//2; q=lstsq(A[:h],y[:h])[0]; return 1-(y[h:]-A[h:]@q).var()/y[h:].var(),q
for n,A in (("icon alone",cols(0)),("program alone",Dm),("both",np.c_[cols(0),Dm])): r,q=test(A); print(f"   35 to 96 s, {n}: explains {r:.3f} of the unseen half; filter on the icon's bytes x10000:",np.round(q[:14]*1e4,1) if n!="program alone" else "")
print("2. the program's bytes heard from 25:20 to 25:50, as whole numbers")
raw=open(sys.argv[3],"rb").read()
for tt in np.arange(1519,1552,3.): p=int((E0-tt)*R/PER)//4*4; print("  ",tt,p,struct.unpack("<14i",raw[p:p+56]))
p0,p1=[int((E0-t)*R/PER)//4*4 for t in (1550,1520)]; a=np.frombuffer(raw[p0:p1],"<i4").astype(float); a=a.clip(-1,1000); a-=a.mean(); r={k:float((a[:-k]*a[k:]).sum()/(a**2).sum()) for k in range(20,300)}; k=max(r,key=r.get); print("   best repeat:",k,"numbers =",4*k,"bytes, likeness",round(r[k],2),"=",round(4*k*PER,0),"samples")
