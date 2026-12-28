"""Is the share lost known without the fit? Titles are random numbers, so they do not count. Times: if a lost upload took time, stretches with more loss would run slower per video held.
clock-loss.py SEASON WIDTH : seconds per video held in stretches of 500, beside the loss each layout claims there; and in BRILL, where the lost ones are known."""
import sys;sys.path.insert(0,'analysis/straighten')
from st import *
S,W=sys.argv[1],sys.argv[2]; z=np.load(f'{TMP}/layout-{S}-{W}.npz'); o=np.load(f'{TMP}/layout-{S}-{W}-old.npz'); t=z['t']; m=np.sort(np.minimum(t[:,0],t[:,1]-back(S))); d=np.diff(m); n=len(m); T=[]
print('videos | seconds between videos: middle, mean (pauses cut at 30) | share lost: old program, new program')
for a in range(0,n-250,500):
    b=min(a+500,n) if n-a>=750 else n; f_=lambda q:(q[b-1]-q[a]+1-(b-a))/(q[b-1]-q[a]+1); T.append((np.minimum(d[a:b-1],30).mean(),f_(o['pos']),f_(z['pos']))); print(f'{a}-{b-1} | {np.median(d[a:b-1]):.0f}, {T[-1][0]:.2f} | {T[-1][1]:.0%}, {T[-1][2]:.0%}')
    if b==n: break
T=np.array(T); from scipy.stats import spearmanr
print('do slower stretches claim more loss? rank correlation: old program %.2f (p %.2f), new program %.2f (p %.2f)'%(*spearmanr(T[:,0],T[:,1]),*spearmanr(T[:,0],T[:,2])))
b=sorted((int(r['number']),int(r['time_utc_epoch'])) for r in csv.DictReader(open('analysis/videos.csv',encoding='utf-8')) if r['series']=='brill'); u=np.array(b); g=np.diff(u[:,0])-1; e=np.diff(u[:,1]); print(f'BRILL, true losses: middle pause {np.median(e[g==0]):.0f} s where none is lost, {np.median(e[g>0]):.0f} s where one is: a lost upload took {(np.median(e[g>0])-np.median(e[g==0]))/np.median(e[g==0]):.0%} of a slot')
s_=np.median(d); print(f'pauses in season {S}: middle {s_:.0f} s; share of 1.5 to 3 times that {((d>=1.5*s_)&(d<=3*s_)).mean():.0%}. In BRILL {((e>=1.5*np.median(e[g==0]))&(e<=3*np.median(e[g==0]))).mean():.0%} of all pauses, {(g>0).mean():.0%} hold a loss; of those with a loss {(e[g>0]>=1.5*np.median(e[g==0])).mean():.0%} are that long, of those without {(e[g==0]>=1.5*np.median(e[g==0])).mean():.0%}')
r=np.diff(o['pos'])-1; print(f'pauses where the old program places a loss: mean {np.minimum(d[r>0],30).mean():.2f} s, elsewhere {np.minimum(d[r==0],30).mean():.2f} s')
