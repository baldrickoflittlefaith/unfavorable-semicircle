"""python3 -I extra.py tab.npz npzdir outdir : time-test power, neighbour swaps, lag-based loss totals, exports"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
from PIL import Image
T=load(sys.argv[1]); per={16:5,17:5,4:10,5:10,7:10,6:9,10:9}
for s,a in ((16,2500),(17,2600),(4,200),(5,200),(7,300),(6,2400),(10,200)):
    t=T['t'][T['season']==s]; x=T['rgb'][T['season']==s].astype(float); n=len(t); d=np.minimum(np.r_[0,np.diff(t)],30.); g=np.load(f'{sys.argv[2]}/s{s}_W100.npz')['g0']; j,k=gaps(g); q=j>=a; j,k=j[q],k[q]; w=np.zeros(n); w[j]=k
    for r in (10,25):
        ker=np.ones(2*r+1)/(2*r+1); sm=np.convolve(d,ker,'same'); lo=np.convolve(w,ker,'same'); y=sm[a+r:n-r]; z=lo[a+r:n-r]; b=np.polyfit(z,y,1)[0]
        rot=[np.polyfit(np.roll(z,h),y,1)[0] for h in range(150,len(z)-150,37)]; print(f'season {s} window {2*r+1}: extra seconds per lost video {b:+.2f} (sd {np.std(rot):.2f}); would be +{per[s]} if each lost video had kept its time slot')
for s,a in ((16,2500),(17,2600)):
    q=T['season']==s; x=T['rgb'][q].astype(float); t=T['t'][q]; g=np.load(f'{sys.argv[2]}/s{s}_W100.npz')['g0']; n=len(x); p=np.arange(n)+g; at=np.full(p[-1]+400,-1); at[p]=np.arange(n); M=np.zeros((n,3)); c=np.zeros(n)
    for o in (-200,-100,100,200):
        v=at[np.clip(p+o,0,len(at)-1)]; ok=(v>=0)&(p+o>=0); M[ok]+=x[v[ok]]; c+=ok
    M/=np.maximum(c,1)[:,None]; i=np.arange(a,n-1); i=i[(c[i]>1)&(c[i+1]>1)&(np.diff(g)[i]==0)]; e=lambda u,v:abs(x[u]-M[v]).sum(1); gain=(e(i,i)+e(i+1,i+1))-(e(i,i+1)+e(i+1,i)); dt=t[i+1]-t[i]
    print('season',s,'share of neighbour pairs better swapped, by interval:',{nm:(round(float((gain[m]>30).mean()),3),int(m.sum())) for nm,m in (('0s',dt==0),('1s',dt==1),('2-3s',(dt>1)&(dt<4)),('4-6s',(dt>3)&(dt<7)),('7s+',dt>6))})
with open(sys.argv[3]+'/gaps.csv','w') as fo:
    fo.write('season,row_width,before_video_index_in_season,lost\n')
    for s in (16,17,4,5,7,6,10):
        g=np.load(f'{sys.argv[2]}/s{s}_W100.npz')['g0']; j,k=gaps(g)
        for a,b in zip(j,k): fo.write(f'{s},100,{a},{b}\n')
def clean(s,W):
    x=T['rgb'][T['season']==s]; g=np.load(f'{sys.argv[2]}/s{s}_W{W}.npz')['g0']; A=picture(x,g,W).astype(float); h=(A==[255,0,255]).all(2); A[h]=0; w=(~h)*1.
    B=A.copy(); 
    for y,c in zip(*np.nonzero(h)):
        for r in range(1,4):
            sl=np.s_[max(0,y-r):y+r+1,max(0,c-r):c+r+1]
            if w[sl].sum()>=2: B[y,c]=np.median(A[sl][w[sl]>0],0); break
    return B.astype(np.uint8)
for s,W in ((16,100),(17,100),(17,114),(4,100),(5,100),(7,100)):
    x=T['rgb'][T['season']==s]; a=picture(x,np.zeros(len(x),int),W,(90,90,90)); b=picture(x,np.load(f'{sys.argv[2]}/s{s}_W{W}.npz')['g0'],W); c=clean(s,W); h=max(len(a),len(b)); pad=lambda z:np.vstack([z,np.full((h-len(z),W,3),90,np.uint8)]); sep=np.full((h,3,3),90,np.uint8)
    im=np.hstack([pad(a),sep,pad(b),sep,pad(c)]); Image.fromarray(im).resize((im.shape[1]*6,h*6),0).save(f'{sys.argv[3]}/season{s}_W{W}_before_gaps_filled.png')
