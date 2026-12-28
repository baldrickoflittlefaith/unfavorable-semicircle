"""draw_space.py : for the eye only. The slid layouts moved so that the wrap runs through the empty background: the column whose 7-column strip holds the largest share of background videos, rows counted alike. Background: brightest channel below 70 (season 17); channels within 45 of each other (4, 5)"""
import sys; sys.path.insert(0,'analysis/season-17-width/frame-slide'); s=open('analysis/season-17-width/frame-slide/draw.py').read(); exec(s[:s.index('for S,W,f in')])
D='work/season-17-width/best-alignments/'
for S,W,f in (('17',116,'work/season-17-width/all/true-116.npz'),('4',92,O+'4-92.npz'),('5',100,O+'5-100.npz')):
    z=np.load(f); x=np.clip(z['x'].astype(float),0,255); p=z['pos'].astype(int); p=p-p[0]; seen=~z['hid'] if 'hid' in z.files else np.ones(len(p),bool); q,sl=slides(x,p,W,seen)
    bg=x.max(1)<70 if S=='17' else np.ptp(x,axis=1)<45
    def best(p):
        H=p.max()//W+1; a=np.full(H*W,np.nan); a[p]=bg; a=a.reshape(H,W); r=[np.nanmean(np.nanmean(np.where(True,np.roll(a,3-c,1)[:,:7],np.nan),1)) for c in range(W)]; return int(np.argmax(r)),max(r),float(np.mean(r))
    import warnings; warnings.simplefilter('ignore'); c0,s0,m0=best(p); c,sh,m=best(q); print(f'season {S}: without slides column {c0}, background {s0:.0%} (all columns {m0:.0%}); with slides column {c}, background {sh:.0%} (all columns {m:.0%})')
    V=[('as placed',p),(f'not slid, wrap moved to column {c0} ({s0:.0%} background)',p+(-c0)%W),(f'slid, wrap moved to column {c} ({sh:.0%} background)',q+(-c)%W)]
    k=7; P=[(t,pic(x,v,W,k)) for t,v in V]; w=W*k+14; I=Image.new('RGB',(w*3,max(i.height for _,i in P)+60),(245,245,245)); d=ImageDraw.Draw(I); d.text((6,2),f'Season {S}, {W} wide, smoothed. Drawing choice, not a tested result',fill=0,font=T(22))
    for j,(t,i) in enumerate(P): d.text((6+j*w,30),t,fill=(70,70,70),font=T(18)); I.paste(i,(6+j*w,54))
    I.save(f'{D}background-seam-{S}.png'); L.append(I)
G=Image.new('RGB',(max(i.width for i in L),sum(i.height+14 for i in L)),(245,245,245)); y=0
for i in L: G.paste(i,(0,y)); y+=i.height+14
G.save(D+'background-seam.png'); print(G.size)
