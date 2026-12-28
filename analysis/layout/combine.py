"""python3 -I combine.py tab.npz videos.csv npzdir outdir : add upload pauses (BRILL's effect: +0.5 interval per loss) to the season alignments"""
import sys,os,csv; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
from PIL import Image
T=load(sys.argv[1])
def shifted(u,sh=.5,bw=.12):
    x=np.linspace(-1,6,141); K=lambda v:np.exp(-.5*((x[:,None]-np.clip(v,-1,6)[None])/bw)**2).sum(1)/len(v)/(bw*2.5066); a,b=K(u+sh),K(u); return np.interp(u,x,np.log((a+.02)/(b+.02)))
def zed(l,j): return (l[j].mean()-l.mean())/(l.std()/np.sqrt(len(j)))
def near(a,b,tol): return np.mean([np.abs(b-v).min()<=tol for v in a])
b=np.flatnonzero(T['season']==99); tm={int(r['number']):int(r['time_utc_epoch']) for r in csv.DictReader(open(sys.argv[2],newline='')) if r['series']=='brill'}; num=T['num'][b]; t=np.array([tm[v] for v in num]); q=np.lexsort((num,t)); X=T['rgb'][b][q].astype(float); s=np.sort(num); u=pause(t[q],1); l=shifted(u)
g,g0,c=align(X,1000,170,q=.004,K=3,KM=4,s2=noise(X,997)); tj=gaps(s-np.arange(len(s)))[0]; pj=gaps(g)[0]
print('BRILL in time order: pause evidence z at true gaps %.1f (n %d), at picture-found gaps %.1f (n %d)'%(zed(l,tj),len(tj),zed(l,pj),len(pj)))
for s,a,W,m,qq,K in ((16,2450,100,.3,.03,4),(17,2600,100,.15,.03,4),(17,2600,114,.1,.03,4),(4,200,100,.3,.15,4),(5,200,100,.3,.15,4),(7,300,100,.3,.15,4)):
    k=T['season']==s; x=T['rgb'][k].astype(float); t=T['t'][k]; l=shifted(pause(t,1)); v=((x-x.mean(0))**2).sum(1).mean()/2; G=1200 if s>15 else 3500
    A=align(x,W,G,q=qq,s2=v*m,K=K,ref=False)[1]; B=align(x,W,G,q=qq,s2=v*m,K=K,ref=False,bonus=l)[1]; f=lambda g:(lambda j,k:(j[j>=a],k[j>=a]))(*gaps(g)); (ja,ka),(jb,kb)=f(A),f(B)
    ea=len(ja)/(len(x)-a); print(f'season {s} W{W} from {a}: picture only lost {ka.sum()} at {len(ja)} places, pause z {zed(l[a:],ja-a):+.1f} (llr {l[ja].mean():+.2f} vs {l[a:].mean():+.2f}); combined lost {kb.sum()} at {len(jb)}, whole season {A[-1]} -> {B[-1]}; combined gaps within 10 of a picture gap {near(jb,ja,10):.2f}, by chance {1-(1-ea)**21:.2f}',flush=True)
    np.savez_compressed(f'{sys.argv[3]}/s{s}_W{W}_time.npz',g=B,g0=B)
    if s==16 or (s==17 and W==100):
        P=[picture(x,z,W) for z in (A,B)]; h=max(map(len,P)); P=[np.vstack([z,np.full((h-len(z),W,3),90,np.uint8)]) for z in P]; im=np.hstack([P[0],np.full((h,3,3),90,np.uint8),P[1]]); Image.fromarray(im).resize((im.shape[1]*7,h*7),0).save(f'{sys.argv[4]}/season{s}_W{W}_picture_vs_picture+time.png')
        with open(f'{sys.argv[4]}/gaps_with_time_s{s}.csv','w') as fo: fo.write('season,row_width,before_video_index_in_season,lost\n'); [fo.write(f'{s},{W},{i},{n}\n') for i,n in zip(*gaps(B))]
