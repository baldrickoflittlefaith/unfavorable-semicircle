"""Shared: load colours and file times, time-only gap rules, masked colour alignment, straightness. Run everything from the project folder."""
import sys,os,csv,ctypes,subprocess,numpy as np
sys.path.insert(0,'analysis/layout')
TMP=os.environ['TIMES_TMP']; os.environ['ALIGN_SO']=TMP+'/old_align.so'
from layout import load,pause,gaps,noise,picture
H='analysis/season-times'; so=TMP+'/masked.so'
if not os.path.exists(so): subprocess.check_call(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',so,H+'/align.c','-lm'])
C=ctypes.CDLL(so); f=ctypes.c_float; i_=ctypes.c_int; P=ctypes.c_void_p
C.forward.restype=ctypes.c_double; C.forward.argtypes=[i_,P,i_,i_,i_,i_,P,P,f,f,f,f,P,P]
T=load('analysis/layout/tab.npz'); COST=(1.,.57)
def season(s):
    k=T['season']==s; return T['rgb'][k].astype(float),T['t'][k].astype(float)
def brill():
    b=np.flatnonzero(T['season']==99); tm={int(r['number']):int(r['time_utc_epoch']) for r in csv.DictReader(open('analysis/videos.csv',newline='')) if r['series']=='brill'}
    num=T['num'][b]; t=np.array([tm[v] for v in num],float); q=np.lexsort((num,t)); s=np.sort(num); miss=np.setdiff1d(np.arange(s.max()),s)
    return t[q],np.searchsorted(s,miss)          # times in time order; place of each lost number
def beat(d): k=np.lib.stride_tricks.sliding_window_view(np.pad(d,100,'reflect'),201); return np.maximum(np.median(k,1),1)
def rule(t,name,c):
    """times only -> number of lost videos placed just before each video"""
    d=np.r_[np.nan,np.diff(t)]; d[0]=np.nanmedian(d); p=beat(d); n=len(d); stop=d>10*p
    if name=='A': e=d/p-1; e[0]=0
    else:
        y=np.cumsum(np.where(stop,0,d-p)); e=np.zeros(n)
        w=np.lib.stride_tricks.sliding_window_view(y,3); m=np.median(w,1); e[3:n-2]=(m[3:]-m[:-3])/p[3:n-2]
        top=np.max(np.lib.stride_tricks.sliding_window_view(np.pad(e,2,constant_values=-9),5),1); first=np.r_[True,e[1:]!=e[:-1]]; e=np.where((e==top)&first,e,0)
    k=np.where(e>c/2,np.maximum(1,np.rint(e/c)),0).astype(int); k[stop]=0; k[0]=0; return k
def match(a,b,tol):
    u=v=m=0
    while u<len(a) and v<len(b):
        if abs(a[u]-b[v])<=tol: m+=1;u+=1;v+=1
        elif a[u]<b[v]: u+=1
        else: v+=1
    return m
def fit(x,W,bonus,hid,G=1200,q=.03,K=4,KM=12,cap=6.,dec=.6,side=.3,tail=.1,m=.15):
    v=((x-x.mean(0))**2).sum(1).mean()/2; y=np.ascontiguousarray(x/np.sqrt(v*m),np.float32); n=len(y)
    pen=np.r_[0,-np.log(q/(1-q))-np.log(1-tail)-np.arange(KM)*np.log(tail)].astype(np.float32); bon=np.zeros(n,np.float32) if bonus is None else np.ascontiguousarray(bonus,np.float32)
    g=np.zeros(n,np.int32); h=np.ascontiguousarray(hid,np.uint8); C.forward(n,y.ctypes.data,W,K,G,KM,pen.ctypes.data,bon.ctypes.data,cap,dec,side,cap*.5,g.ctypes.data,h.ctypes.data); return g
def shifted(u,sh=.5,bw=.12):   # as in analysis/layout/combine.py
    x=np.linspace(-1,6,141); K=lambda v:np.exp(-.5*((x[:,None]-np.clip(v,-1,6)[None])/bw)**2).sum(1)/len(v)/(bw*2.5066); a,b=K(u+sh),K(u); return np.interp(u,x,np.log((a+.02)/(b+.02)))
OFF=[o for o in range(-12,13) if abs(o)>=6]
def pairs(x,g,W,test):
    """for each scored video: difference to the pixel above, and mean difference to those 6 to 12 columns beside it (nan if absent)"""
    n=len(x); p=np.arange(n)+g; at=np.full(p[-1]+1,-1); at[p]=np.arange(n); i=np.flatnonzero(test)
    def D(o):
        q=p[i]-W+o; r=np.full(len(i),np.nan); ok=(q>=0)&(q<p[i]); v=np.where(ok,at[np.clip(q,0,len(at)-1)],-1); z=v>=0; r[z]=abs(x[i[z]]-x[v[z]]).sum(1); return r
    a=D(0); B=np.array([D(o) for o in OFF]); c=(~np.isnan(B)).sum(0); b=np.where(c>0,np.nansum(B,0)/np.maximum(c,1),np.nan); ok=~np.isnan(a)&~np.isnan(b); return i[ok],a[ok],b[ok]
def straight(x,g,W,test): _,a,b=pairs(x,g,W,test); return 1-a.sum()/b.sum()
def hidden(n): return np.arange(n)%5==2
