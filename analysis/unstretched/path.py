"""path.py WORK NAME : the best path of the stretcher's reader that stays inside its 25 ms band, for the whole video at once. Needs raw_*.npz from restore.py. -> WORK/path_NAME.npz
Also the same search with a wrong step, as the comparison."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../stretching'); sys.dont_write_bytecode=True
import numpy as np,torch; from scipy.signal import butter,sosfiltfilt; from scipy.fft import rfft,irfft
W,name=sys.argv[1:3]; S,OV,O=5160,352,1103; n=S-OV; N=1<<14
P={'neo':1052,'form0':2796,'form1':756,'form2':4688}; P=P[name] if name in P else int(np.load(f'{W}/raw_{name}.npz')['p']); D0=346.525 if name in ('neo','own15') else 1219.8
xs=[np.load(f'{W}/raw_{q}.npz')['x'].astype(float) for q in (('neo-left','neo-right') if name=='neo' else (name,))]; ys=[sosfiltfilt(butter(3,[150,9000],'band',fs=44100,output='sos'),x) for x in xs]
K=(len(ys[0])-P)//S-1
if name=='neo': K=min(K,3838)
def table(D,ks):
    """r[k,d]: how well piece k+1 fits piece k if it starts d samples further on, d from -O+1 to O-1 round the step"""
    d=np.arange(-O+1,O)+int(round(D)); out=np.empty((len(ks),len(d)),'f4'); m=n-np.abs(d); hi=np.where(d>=0,n,n+d); lo=np.maximum(d,0); b1=np.where(d>=0,m,n); b0=np.where(d>=0,0,-d)
    for a in range(0,len(ks),500):
        kk=ks[a:a+500]; num=0; ea=0; eb=0
        for y in ys:
            Z=np.lib.stride_tricks.sliding_window_view(y,n)[P+OV+S*np.r_[kk]]; Y=np.lib.stride_tricks.sliding_window_view(y,n)[P+OV+S*(np.r_[kk]+1)]
            num=num+irfft(np.conj(rfft(Y,N))*rfft(Z,N),N)[:,d%N]; ca=np.pad(np.cumsum(Z*Z,1),((0,0),(1,0))); cb=np.pad(np.cumsum(Y*Y,1),((0,0),(1,0))); ea=ea+ca[:,hi]-ca[:,lo]; eb=eb+cb[:,b1]-cb[:,b0]
        out[a:a+500]=num/np.sqrt(ea*eb+1e-9)
    return out
def best(D,ks):
    """Viterbi. State: place o of the piece in the seek window."""
    global TAB
    r0=int(round(D))
    if (r0,len(ks)) not in TAB: TAB={(r0,len(ks)):table(D,ks)}
    R=TAB[(r0,len(ks))]; G=torch.tensor(np.log(np.maximum(1.02-R,.02)).astype('f4'),device='cuda'); v=torch.zeros(O,device='cuda'); bp=torch.empty((len(ks),O),dtype=torch.int16,device='cuda'); o=torch.arange(O,device='cuda'); base=o[:,None]-o[None,:]
    IX={f:(base+f+O-1).clamp(0,2*O-2) for f in (-2,-1,0,1,2)}                     # new o (row) minus old o (column)
    for i,k in enumerate(ks):
        f=int(round((k+1)*D))-int(round(k*D))-r0                                 # the step is a fraction; whole samples are used
        v,j=(v[None,:]-G[i][IX[f]]).max(1); bp[i]=j.short(); v=v-v.max()
    v=v.cpu().numpy(); bp=bp.cpu().numpy()
    q=np.empty(len(ks)+1,int); q[-1]=v.argmax()
    for i in range(len(ks)-1,-1,-1): q[i]=bp[i,q[i+1]]
    pos=np.array([int(round(k*D)) for k in np.r_[ks,ks[-1]+1]])+q; mv=np.diff(pos); fit=np.array([R[i,min(max(mv[i]-r0+O-1,0),2*O-2)] for i in range(len(ks))]); return pos,q,fit
TAB={}
part=np.arange(0,min(K,1500)); print(name,'pieces',K+1)
for D in (D0*.95,D0*.98,D0,D0*1.02,D0*1.05): f=best(D,part)[2]; print('  step %.1f, first %d pieces: fit .8 or more %.3f, middle %.3f'%(D,len(part),(f>.8).mean(),np.median(f)),flush=True)
G=[D0+e for e in ((-.3,-.2,-.1,0,.1,.2) if name in ('neo','own15') else (-.1,-.07,-.05,-.03,-.01,.01,.03,.05,.1))]; res=[]
for D in G:
    pos,q,f=best(D,np.arange(K)); res.append((-np.log(1.02-f).sum()*-1,D)); s=-np.log(1.02-f).sum(); res[-1]=(s,D,pos,q,f); print('  step %.3f whole video: total %.1f, .8 or more %.4f, places used %d to %d'%(D,s,(f>.8).mean(),q.min(),q.max()),flush=True)
s,D,pos,q,f=max(res,key=lambda r:r[0]); print('  best step %.3f -> slowed %.4f times; fit: .8 or more %.4f, .9 or more %.4f, middle %.3f, lowest %.3f; restored length %.2f s'%(D,S/D,(f>.8).mean(),(f>.9).mean(),np.median(f),f.min(),(pos[-1]-pos[0]+S)/44100))
np.savez(f'{W}/path_{name}.npz',pos=pos,q=q,fit=f,p=P,D=D)
