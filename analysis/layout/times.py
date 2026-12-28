"""python3 -I times.py tab.npz file.npz season first : do inferred gaps fall on long intervals / pauses?"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
T=load(sys.argv[1]); s=int(sys.argv[3]); a=int(sys.argv[4]); t=T['t'][T['season']==s]; d=np.diff(t).astype(float)
for nm in ('g0','g'):
    g=np.load(sys.argv[2])[nm]; j,k=gaps(g); q=j>=a; j=j[q];k=k[q]; n=len(t); w=np.zeros(n); w[j]=k
    print('season',s,nm,'from',a,'lost',k.sum(),'places',len(j)); idx=np.arange(a,n)
    for name,y in (('interval clipped 30',np.minimum(d,30)),('pause>60',(d>60)*1.),('interval 8-14',((d>=8)&(d<=14))*1.)):
        y=np.r_[0,y]; o=[]
        for r in (0,2,5,10,20):
            ker=np.ones(2*r+1)/(2*r+1); sm=np.convolve(y,ker,'same'); m=sm[j].mean(); 
            # exact circular-shift null: value at every rotation of the gap list
            f=np.fft.rfft(sm[a:]); h=np.zeros(n-a); h[j-a]=1; R=np.fft.irfft(f*np.conj(np.fft.rfft(h)),n-a)/len(j); o.append('r%d %.2f vs %.2f p%.3f'%(r,m,R.mean(),(R>=m-1e-9).mean()))
        print('  ',name,'|',' ; '.join(o))
