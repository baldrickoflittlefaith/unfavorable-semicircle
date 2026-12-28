"""wiki_pictures.py : the drawings on the wiki. Left: as posted. Middle: as placed, wrap moved into the background. Right: the same after the slides of CHECKS.txt. Smoothed over the empty places; same rules as draw_space.py. Not a tested result"""
import warnings; warnings.simplefilter('ignore')
s=open('analysis/season-17-width/frame-slide/draw_space.py').read(); exec(s[s.index('import sys'):s.index("D='work")])
def best(p,W,bg):
    H=p.max()//W+1; a=np.full(H*W,np.nan); a[p]=bg; a=a.reshape(H,W); r=[np.nanmean(np.nanmean(np.roll(a,3-c,1)[:,:7],1)) for c in range(W)]; return int(np.argmax(r)),max(r)
for S,W,f in (('17',116,'work/season-17-width/all/true-116.npz'),('4',92,O+'4-92.npz'),('5',100,O+'5-100.npz')):
    z=np.load(f); x=np.clip(z['x'].astype(float),0,255); p=z['pos'].astype(int); p=p-p[0]; seen=~z['hid'] if 'hid' in z.files else np.ones(len(p),bool); q,sl=slides(x,p,W,seen); bg=x.max(1)<70 if S=='17' else np.ptp(x,axis=1)<45
    c0,s0=best(p,W,bg); c,sh=best(q,W,bg); n=len(x); H=n//W+1; a=np.full((H*W,3),255.); a[:n]=x; k=6
    P=[Image.fromarray(a.reshape(H,W,3).astype(np.uint8)).resize((W*k,H*k),0),pic(x,p+(-c0)%W,W,k),pic(x,q+(-c)%W,W,k)]; I=Image.new('RGB',(3*W*k+36,max(i.height for i in P)),(255,255,255))
    for j,i in enumerate(P): I.paste(i,(j*(W*k+18),0))
    I.save(f'analysis/season-17-width/frame-slide/season-{S}-framed.png'); print(f'season {S}: slides {sl}; wrap at column {c0} ({s0:.0%} background), after the slides {c} ({sh:.0%})',I.size)
