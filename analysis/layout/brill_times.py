"""python3 -I brill_times.py tab.npz videos.csv : picture-only, time-only, combined gap finding on BRILL sorted by upload time"""
import sys,os,csv; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
T=load(sys.argv[1]); b=np.flatnonzero(T['season']==99); num=T['num'][b]; rgb=T['rgb'][b].astype(float); tm={int(r['number']):int(r['time_utc_epoch']) for r in csv.DictReader(open(sys.argv[2],newline='')) if r['series']=='brill'}; t=np.array([tm[v] for v in num])
def score(tj,e,name,g=None,truth=None):
    e=np.sort(e); o=[]
    for tol in (2,5,10,25,50):
        u=v=m=0
        while u<len(tj) and v<len(e):
            if abs(tj[u]-e[v])<=tol:m+=1;u+=1;v+=1
            elif tj[u]<e[v]:u+=1
            else:v+=1
        o.append('%d: R%.2f P%.2f'%(tol,m/len(tj),m/max(1,len(e))))
    x=''
    if g is not None: d=g-truth; d-=int(np.median(d)); x='| exact %.2f within1 %.2f'%((d==0).mean(),(abs(d)<=1).mean())
    print(name,'found',len(e),' '.join(o),x,flush=True)
for order in ('number','time'):
    q=np.argsort(num) if order=='number' else np.lexsort((num,t)); N=num[q]; X=rgb[q]; tt=t[q]; n=len(N)
    miss=np.setdiff1d(np.arange(N.max()),N); s=np.sort(N); tj=np.searchsorted(s,miss); truth=N-np.arange(n) if order=='number' else np.searchsorted(miss,np.arange(n)+np.searchsorted(miss,s))
    if order=='time': print('time order moves',(np.argsort(q)!=np.argsort(np.argsort(num))).mean() if 0 else round(float((N!=s).mean()),3),'of videos'); truth=s-np.arange(n)
    gap=np.zeros(n,bool); gap[tj]=True; half=np.arange(n)//1000%2
    v=((X-X.mean(0))**2).sum(1).mean()/2; s2=max(noise(X,997),0); L={}
    for m in (1,3,5):
        u=pause(tt,m); l=np.zeros(n)
        for h in (0,1):
            f=half!=h; x,r=fit(u[f],gap[f]); l[half==h]=np.interp(u[half==h],x,r)
        L[m]=l; print(order,'sum of',m,'median pause ratio gap %.2f else %.2f; llr mean at gaps %.2f else %.2f'%(np.median(u[gap]),np.median(u[~gap]),l[gap].mean(),l[~gap].mean()))
        o=[];w=l.copy()
        for _ in range(116): j=int(w.argmax()); o.append(j); w[max(0,j-3):j+4]=-99
        score(tj,np.array(o),f'  time only m{m}')
    for m in (0,1,3,5):
        g,g0,c=align(X,1000,170,q=.004,K=3,KM=4,s2=s2,bonus=None if m==0 else L[m]); j,k=gaps(g); score(tj,np.repeat(j,k),'  picture only' if m==0 else f'  combined m{m}',g,truth)
        if m==0: G=g
    d=np.r_[0,np.diff(tt)].astype(float); d=np.clip(d,-60,120)
    for nm,gg in (('true gaps',truth),('picture-found gaps',G)):
        w=np.r_[0,np.diff(gg)].astype(float); 
        for r in (10,25): ker=np.ones(2*r+1)/(2*r+1); print('  slope, extra s per lost video,',nm,2*r+1,round(float(np.polyfit(np.convolve(w,ker,'same')[r:-r],np.convolve(d,ker,'same')[r:-r],1)[0]),2),end=';')
    print()
