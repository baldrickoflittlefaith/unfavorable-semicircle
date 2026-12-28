"""Step 3: do time-only gaps fall where the colours-only gaps are?  agree.py RULE COST"""
from common import *
R,c=sys.argv[1],float(sys.argv[2]); L=[r for r in csv.DictReader(open('analysis/layout/gaps.csv'))]
for s,a in ((16,2450),(17,0),(17,2600)):
    x,t=season(s); k=rule(t,R,c)[a:]; d=np.minimum(np.r_[0,np.diff(t)],30)[a:]; n=len(k); j=np.array([int(r['before_video_index_in_season']) for r in L if r['season']==str(s) and r['row_width']=='100']); lost=sum(int(r['lost']) for r in L if r['season']==str(s) and int(r['before_video_index_in_season'])>=a); j=j[j>=a]-a
    z=np.convolve(k>0,np.ones(7),'same')>0; e=np.convolve(d,np.ones(7)/7,'same'); S=np.arange(50,n-50)
    print(f'season {s} from {a}: colour gaps {lost} at {len(j)} places; time gaps {k.sum()} at {(k>0).sum()} places')
    for nm,v in (('share of colour gaps with a time gap within 3',z),('seconds per video within 3 of a colour gap',e)):
        m=v[j].mean(); o=np.array([v[(j+q)%n].mean() for q in S]); print(f'   {nm}: {m:.3f}; slid {o.mean():.3f}, 1% to 99% {np.percentile(o,1):.3f} to {np.percentile(o,99):.3f}; as good {(o>=m-1e-9).mean():.1%} of {len(S)} slides')
