"""pictures.py SEASON WIDTH [old|new] : (old or new: that program alone, with the better order) from the saved layout: rows, start, border (17), before/after, inverted, filled, shuffled, table. Whole pixels, no smoothing."""
import sys;sys.path.insert(0,'analysis/straighten')
from st import *
from PIL import Image,ImageDraw
S,W=sys.argv[1],int(sys.argv[2]); OLD='-'+sys.argv[3] if len(sys.argv)>3 else ''; z=np.load(f'{TMP}/layout-{S}-{W}{OLD}.npz'); x,pos,cer,hs=z['x'],z['pos'].astype(int),z['cer'],z['hs']; n=len(x); rng=np.random.default_rng(4); K=6 if W>=60 else 10; OUT=f'{H}/season-{S}'+(OLD+'-program' if OLD else '')
CAND=np.array([(255,0,255),(0,255,0),(255,0,0),(0,255,255),(255,128,0),(128,0,255),(255,255,0)],float)
def far(x): return CAND[np.argmax([min(np.sqrt(((x-c)**2).sum(1)).min(),np.sqrt((((255-x)-c)**2).sum(1)).min()) for c in CAND])]
mark=far(x); print('command: pictures.py',S,W); print(f'season {S}, {W} wide: missing places are drawn in {mark.astype(int).tolist()}, nearest colour in the picture or its inverse {min(np.sqrt(((x-mark)**2).sum(1)).min(),np.sqrt(((255-x-mark)**2).sum(1)).min()):.0f} levels away')
def grid(p,y,fill): h=p.max()//W+1; A=np.full((h*W,3),np.nan); A[p]=y; return A.reshape(h,W,3)
def cutting(p,y,order=None):
    """seam: difference across each cut between neighbouring columns, by row"""
    A=grid(p,y,None); B=np.roll(A,1,1); B[1:,0]=A[:-1,-1]; B[0,0]=np.nan; return abs(A-B).sum(2)            # d[r,c]: between column c-1 and c
d=cutting(pos,x); mean=lambda d:np.nanmean(d,0)/np.nanmean(d); m=mean(d); c0=int(m.argmax()); bo=np.array([mean(d[rng.integers(0,len(d),len(d))]).argmax() for _ in range(200)]); off=(bo-c0+W//2)%W-W//2; lo,hi=np.percentile(off,[2.5,97.5])
sh=np.array([np.nanmax(np.nanmean(np.where(np.isnan(d),np.nan,np.take_along_axis(d,rng.permuted(np.tile(np.arange(W),(len(d),1)),axis=1),1)),0))/np.nanmean(d) for _ in range(200)])
known=hi-lo<=5 and (sh>=m.max()).mean()<=.05; print(f'start, by the seam: cut before column {c0} (difference {m.max():.2f} of the usual), range {c0+lo:.0f} to {c0+hi:.0f}, as good with columns shuffled in each row {(sh>=m.max()).mean():.0%}: {"known" if known else "unknown"}; so {(W-c0)%W} videos (or that plus whole rows) lost before the first')
cut=c0 if known else 0
if S=='17':
    v=x.mean(1); hh=np.histogram(v,256,(0,256))[0].astype(float); q=np.arange(256); w0=np.cumsum(hh); mu=np.cumsum(hh*q); s=(mu[-1]*w0/w0[-1]-mu)**2/np.maximum(w0*(w0[-1]-w0),1); th=s.argmax(); dark=v<=th
    def ground(p):
        nd=np.bincount(p[dark]%W,minlength=W); na=np.bincount(p%W,minlength=W); f=lambda a:sum(np.roll(a,k) for k in (-2,-1,0,1,2)); return int((f(nd)/f(na)).argmax()),(f(nd)/f(na)).max()
    def border(p,c):
        q=p+(W-c)%W; h=q.max()//W+1; L=np.full((h,W),-1); L[q//W,q%W]=~dark; o=[];bad=[]
        for r in range(h):
            k=np.flatnonzero(L[r]>=0)
            if len(k)<20: o.append((np.nan,)*2);continue
            a,b=L[r][k[:3]],L[r][k[-3:]]; 
            if (a==0).sum()<2 or (b==0).sum()<2: bad.append(r)
            g=np.flatnonzero(L[r]==1); run=np.split(g,np.flatnonzero(np.diff(g)>2)+1) if len(g) else []; o.append((max(run,key=len)[0],max(run,key=len)[-1]) if run else (np.nan,)*2)
        o=np.array(o); s=abs(np.diff(o,axis=0)); return o,bad,[f'{np.nanmedian(s[:,k]):.0f}/{np.nanpercentile(s[:,k],90):.0f}' for k in (0,1)],h
    cg,sg=ground(pos); o,bad,s,h=border(pos,cg); cut=cg; print(f'start, by the ground (rule 2, threshold {th}, {dark.mean():.0%} dark): cut before column {cg}, {sg:.0%} of the 5 columns dark. {h} rows; rows that do not begin and end in the ground ({len(bad)}): {bad}'); print(f'border step from row to row, middle/90%: left {s[0]}, right {s[1]}')
    old=np.load('analysis/layout/kept/s17_W100.npz')['g0']; xf,tf,nf=season(17,'file'); 
    ix={v[1]:k for k,v in enumerate(nf)}
    dn=dark.copy(); x_=x; po=np.empty(n,int); vid=z['vid']
    for k in range(n): po[k]=ix[vid[k]]+old[ix[vid[k]]]
    W_=W; W=100; co,so_=ground(po); oo,bo_,sb,ho=border(po,co); print(f'old layout (100 wide): cut {co}, {ho} rows, rows not in the ground ({len(bo_)}): {bo_}; border step left {sb[0]}, right {sb[1]}'); W=W_
    r=np.diff(np.r_[-1,pos])-1; r[0]=0; q=[]
    for _ in range(20): pp=np.cumsum(rng.permutation(r)+1)-1; cc,_=ground(pp); q.append(border(pp,cc)[2:3][0])
    print('with the gaps shuffled (20):',' '.join(f'{a}|{b}' for a,b in q))
    lp=pos[2600:]; lw=x[2600:].mean(1); cb=np.bincount(lp%W,lw,W)/np.maximum(1,np.bincount(lp%W,minlength=W)); page=np.array([np.roll(cb,-c)[[0,1,-1,-2]].mean() for c in range(W)]); cut=int(page.argmin()); print(f'drawn with the cut of the wiki page (darkest four columns beside it, videos from 2,600 on, as analysis/season17-offset): column {cut}'); co=80
q=pos+(W-cut)%W; h=q.max()//W+1; row=q//W; col=q%W; r=np.diff(np.r_[-1,pos])-1; r[0]=0
print(f'{h} rows, {n} videos, {r.sum()} missing between the first and the last ({r.sum()/(n+r.sum()):.0%}), at {(r>0).sum()} places, longest run {r.max()}; last row ends at column {col[row==h-1].max()}; places in all {q.max()+1} from the cut')
src=open(H+'/creep.py').read(); exec(src[src.index('def apparent'):src.index('def slant')]); AP=[('all',np.ones(n,bool)),('first half',np.arange(n)<n//2),('second half',np.arange(n)>=n//2)]
for nm_,b_ in AP: a_=apparent(x,pos,W,b_); print(f'apparent k at 1, 2, 5, 10 rows, {nm_}:',' '.join(f'{v[0]:+.1f} ({v[1]:.3f}; at 0 {v[2]:.3f})' for v in a_))
# rows
T=[];worst=[];print('row: videos, missing, straightness on hidden videos, share of videos kept in place within 1 and within 3 columns, mark')
for k in range(h):
    i=np.flatnonzero(row==k); c=cer[i]; g=~np.isnan(hs[i,0]); st_=1-hs[i][g,0].sum()/hs[i][g,1].sum() if g.sum()>=10 else np.nan; e=~np.isnan(c); kp=np.nan if e.sum()<5 else (c[e]>=.8).mean(); 
    kp3=np.nan if e.sum()<5 else (z['cer3'][i][e]>=.8).mean()
    torn=(st_<0) or (kp<.5) or not np.isfinite(st_) or not np.isfinite(kp); T.append((k,len(i),st_,kp,torn)); worst+=[k] if not kp3>=.5 or st_<0 else []; lost=(W if k<h-1 else (col[i].max()+1 if len(i) else 0))-len(i)-((W-cut)%W if k==0 else 0); print(f'  {k:3}: {len(i):3} {lost:3} {st_:6.2f} {kp:5.2f} {kp3:5.2f} {"UNCERTAIN" if torn else ""}')
bad=[t[0] for t in T if t[4]]; print(f'uncertain rows {len(bad)} of {h}: {bad}'); print(f'of these, uncertain by more than 3 columns {len(worst)}: {worst}')
def show(p,y,inv=False,fill=None,marks=()):
    A=grid(p,255-y if inv else y,None); 
    if fill=='near':
        B=A.copy()
        while np.isnan(B[...,0]).any():
            P=np.pad(B,((1,1),(1,1),(0,0)),constant_values=np.nan); N=np.stack([P[:-2,1:-1],P[2:,1:-1],P[1:-1,:-2],P[1:-1,2:]]); c=(~np.isnan(N[...,0])).sum(0); g=np.isnan(B[...,0])&(c>0); B[g]=(np.nansum(N,0)/np.maximum(c,1)[...,None])[g]
        A=B
    e=np.isnan(A[...,0]); A[e]=mark; f=np.flatnonzero(e.reshape(-1)); A=A.reshape(-1,3); first,last=p.min(),p.max()
    if fill is None: A[:first]=45; A[last+1:]=45
    im=np.clip(A,0,255).round().astype(np.uint8).reshape(-1,W,3).repeat(K,0).repeat(K,1); H_=im.shape[0]; side=np.full((H_,2*K,3),45,np.uint8)
    for k in marks: side[k*K:(k+1)*K,K//2:]=255 if k in worst else 140
    return np.hstack([side,im])          # bar at the left edge: row still uncertain
LOST=r.sum()/(n+r.sum()); NOTE=f"Pairs truly one above the other (within 1) on known pictures: {'51, 39, 25' if 'old' in OLD else '48, 39, 31'} of 100 at 10, 20, 35% missing. Here: {LOST:.0%}."
def note(a,extra=()):
    lines=[*extra,('Blank colour: missing. ' if not extra else '')+'Edge bar: row uncertain, grey by 1 to 3 columns, white by more.','Slant and width of the whole are not fixed by the data.',NOTE]+(['Left: before. Right: after.'] if a.shape[1]>W*K*1.5 else [])
    im=Image.new('RGB',(a.shape[1],14*len(lines)+6),(20,20,20)); d=ImageDraw.Draw(im)
    for j,l in enumerate(lines): d.text((4,3+14*j),l,fill=(220,220,220))
    return np.vstack([a,np.asarray(im)])
def join(a,b): h=max(len(a),len(b)); f=lambda u:np.vstack([u,np.full((h-len(u),u.shape[1],3),45,np.uint8)]); return np.hstack([f(a),np.full((h,4*K,3),20,np.uint8),f(b)])
xf,_,_=season(S,'file'); P0=np.arange(n)
for inv,nm in ((0,''),(1,'-inverted')):
    Image.fromarray(note(join(show(P0,xf,inv),show(q,x,inv,marks=bad)))).save(f'{OUT}-before-after{nm}.png'); Image.fromarray(note(show(q,x,inv,marks=bad))).save(f'{OUT}{nm}.png'); Image.fromarray(note(show(q,x,inv,'near',bad),('FILLED: missing places take the mean of their neighbours; not evidence.',))).save(f'{OUT}-filled{nm}.png')
Image.fromarray(join(show(q,x),show(z['shp'].astype(int),z['shx']))).save(f'{OUT}-shuffled.png')
if S in('16','17'):
    g=np.load(f'analysis/layout/kept/s{S}_W100.npz')['g0']; W1=W; W=100; po=np.arange(n)+g; c=co if S=='17' else 0; a=show(po+(100-c)%100,xf); a2=show(po+(100-c)%100,xf,True); W=W1
    Image.fromarray(note(join(a,show(q,x,marks=bad)))).save(f'{OUT}-old-new.png'); Image.fromarray(note(join(a2,show(q,x,True,marks=bad)))).save(f'{OUT}-old-new-inverted.png')
with open(f'{OUT}.csv','w') as f_:
    f_.write('season,position,colour,row,column,title_number,youtube_id,program,kept_in_layouts,row_uncertain\n')
    for k in range(n): f_.write(f'{S},{q[k]},{"".join("%02x"%int(v) for v in x[k])},{row[k]},{col[k]},{z["num"][k]},{z["vid"][k]},{"old" if z["low"][k] else "new"},{"" if np.isnan(cer[k]) else "%.2f"%cer[k]},{int(row[k] in bad)}\n')
