"""python3 -B measure.py FRAMES.pkl > measure.txt : counts and describes dots, by the marks in CHECKS.txt. Writes survey.tsv here."""
import sys,pickle,re,os,numpy as np,collections as C
R=pickle.load(open(sys.argv[1],'rb')); T,S,STR=10,.3,30; DATES=dict(l.rstrip('\n').split('\t') for l in open('dates.tsv'))
def near(a,r=2):
    n,h,w=a.shape; p=np.pad(a,((0,0),(r,r),(r,r))); o=a.copy()
    for i in range(2*r+1):
        for j in range(2*r+1): np.maximum(o,p[:,i:i+h,j:j+w],out=o)
    return o
def dots(F):
    F=F.astype(np.float32); Y=F[:,0]; n=len(Y); b=np.median(F.reshape(n,3,-1),2); d=Y-b[:,0,None,None]; a=abs(d)
    flat=np.mean(a<6,axis=(1,2)); m=(a>T)&(a>=S*near(a)); c=np.hypot(F[:,1]-b[:,1,None,None],F[:,2]-b[:,2,None,None]); return b[:,0],b,d,m,c,flat
G=C.OrderedDict(); [G.setdefault((r['channel'],r['series'],r['kind']),[]).append(r) for r in R]
def usual(x): return int(np.bincount(x).argmax()) if len(x) else -1
head='date channel series kind files size seconds frames usable flat has_dots usual_all usual mean lo hi key_usual key_mean dark_share kind_of_light dark_on_mid one_pixel_ratio coloured same_place_steady same_place_changed even n_strong share_with_strong'.split()
print('\t'.join(head)); rows=[]
for (ch,s,k),L in G.items():
    c=C.defaultdict(list); keep=[0,0]; chg=[0,0]; places=[]; nstrong=0
    for r in L:
        for kind,t,F in r['parts']:
            if not len(F): continue
            Y,b,d,m,col,flat=dots(F); st=m&(abs(d)>STR); n=m.sum((1,2)); use=(Y>=60)&(Y<=200); q='key' if kind=='key' else 'f'
            c[q+'n']+=list(n); c[q+'use']+=list(use); c[q+'strong']+=list(st.sum((1,2)))
            if kind=='key': continue
            c['flat']+=list(flat); f,y,x=np.nonzero(st); v=d[f,y,x]; c['d']+=list(v); c['mid']+=list(use[f]); c['col']+=list(col[f,y,x]); h,w=d.shape[1:]
            e=np.pad(d,((0,0),(1,1),(1,1)),constant_values=np.nan)
            if len(f): c['nb']+=list(np.nanmean([e[f,y,x+1],e[f,y+2,x+1],e[f,y+1,x],e[f,y+1,x+2]],0)/v)
            places+=list(zip(y*5//h,x*5//w))
            if kind=='run' and len(F)>1:
                sd=np.abs(np.diff(b,axis=0)).max(1)<=1; A=st[:-1]; B=m[1:]&(np.sign(d[1:])==np.sign(d[:-1]))
                hit=(A&B).sum((1,2)); a=A.sum((1,2)); keep[0]+=hit[sd].sum(); keep[1]+=a[sd].sum(); chg[0]+=hit[~sd].sum(); chg[1]+=a[~sd].sum()
    if not c['fn']: print('no frames',s); continue
    n=np.array(c['fn']); use=np.array(c['fuse']); stn=np.array(c['fstrong']); d=np.array(c['d']); U=n[use] if use.sum()>=20 else n; su=stn[use] if use.sum()>=20 else stn
    sh=np.mean(su>0); mid=np.array(c['mid'],bool); kn=np.array(c['keyn'],int); ku=np.array(c['keyuse'],bool); kk=kn[ku] if len(kn) and ku.sum()>=5 else kn
    has='CANT TELL' if use.sum()<20 else 'yes' if sh>=.5 else 'none' if sh<.05 else 'unclear'
    dk=np.mean(d<0) if len(d) else np.nan; dm=np.mean(d[mid]<0) if mid.sum()>9 else np.nan
    cnt=C.Counter(places); obs=np.array([cnt.get((i,j),0) for i in range(5) for j in range(5)]); ev=((obs-obs.mean())**2/max(obs.mean(),1e-9)).sum()/24 if obs.sum()>=200 else np.nan
    o=[DATES.get(s,'?'),ch,s,k,len(L),f"{L[0]['w']}x{L[0]['h']}",round(np.median([r['seconds'] for r in L])),len(n),int(use.sum()),f"{np.mean(np.array(c['flat'])>.8):.2f}",has,usual(n),usual(U),f"{U.mean():.2f}",*np.percentile(U,[5,95]).round().astype(int),usual(kk),f"{kk.mean():.2f}" if len(kk) else '',f"{dk:.2f}",'-' if not len(d) else 'dark only' if dk>.9 else 'light' if dk<.1 else 'mixed',f"{dm:.2f}",f"{np.median(c['nb']):.2f}" if c['nb'] else '',f"{np.mean(np.array(c['col'])>6):.2f}" if len(d) else '',f"{keep[0]/keep[1]:.2f}({keep[1]})" if keep[1] else '',f"{chg[0]/chg[1]:.2f}({chg[1]})" if chg[1] else '',f"{ev:.2f}",len(d),f"{sh:.2f}"]
    rows.append(o); print('\t'.join(map(str,o)))
rows.sort(key=lambda o:o[0]); open('survey.tsv','w').write('\n'.join('\t'.join(map(str,o)) for o in [head]+rows)+'\n')
