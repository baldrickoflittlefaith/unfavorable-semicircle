"""python3 -B pairs.py PROJECT BRILL_AVERAGES.npz BRILL_LIST.txt > pairs.txt : step 3b and 3d. Pairs of videos with the same colour, and how many also have the same sound,
against 1,000 shuffles of the sounds inside each season. The two BRILL files are made by ../brill-dots/average.py"""
import sys,csv,os,gzip,numpy as np,collections as C
P,A,L=sys.argv[1:4]; sys.path.insert(0,P+'/analysis/brill-dots'); from dots import load,find
g=np.random.default_rng(1); z=np.load(P+'/analysis/layout/tab.npz',allow_pickle=True); R=list(csv.DictReader(gzip.open(P+'/analysis/hunt/kept/videos-first-version.csv.gz','rt',encoding='utf-8')))   # the order tab.npz was made in; videos.csv was sorted differently later; assert [int(r['number'] or -1) for r in R]==[int(x) for x in z['num']]
o=np.array([r['series']!='brill' for r in R]); sea=np.array([int(r['season'] or 0) for r in R]); T={r['youtube_id']:r['transcript'] or r['audio_md5'] for r in csv.DictReader(open(P+'/transcripts/retranscribed.csv'))}; ch=np.array([T.get(r['youtube_id']) or r['audio_md5'] for r in R]); col=np.rint(np.c_[z['y'],z['u'],z['v']]).astype(int)
old=np.array([[int(r[k] or -1) for k in 'rgb'] for r in R]); bad=o&((abs(old-z['mrgb']).max(1)>12)|(z['y']==0)); print('videos left out because two earlier colour readings disagree or failed:',bad.sum(),[R[i]['title'] for i in np.flatnonzero(bad)[:12]]); o&=~bad
print('check: brightness of the darkest videos',np.unique(col[o,0])[:5],'colour planes there',col[o&(col[:,0]==16),1:].mean(0))
def pairs(keys,snd,idx):
    """pairs inside idx with equal key; returns the two ends"""
    G=C.defaultdict(list); [G[k].append(i) for k,i in zip(keys,idx)]; a=[];b=[]
    for v in G.values():
        if len(v)>1:
            v=np.array(v); i,j=np.triu_indices(len(v),1); a.append(v[i]); b.append(v[j])
    return (np.concatenate(a),np.concatenate(b)) if a else (np.zeros(0,int),)*2
def test(name,sel,key,snd,grp,n=1000):
    tot=0; same=0; sh=np.zeros(n)
    for s in np.unique(grp[sel]):
        idx=np.flatnonzero(sel&(grp==s)); a,b=pairs([key(i) for i in idx],snd,idx)
        if not len(a): continue
        tot+=len(a); same+=(snd[a]==snd[b]).sum(); al=np.flatnonzero(grp==s); w=snd.copy()
        for q in range(n): w[al]=snd[g.permutation(al)]; sh[q]+=(w[a]==w[b]).sum()
    lo,hi=np.percentile(sh,[.5,99.5]) if tot else (0,0)
    print(f"{name:62s} same picture {tot:7d}  same sound too {same:6d}  luck {sh.mean():8.1f} ({lo:.0f} to {hi:.0f})  chance of so few {np.mean(sh<=same):.3f}",flush=True)
code=np.unique(ch,return_inverse=True)[1]; Y=col[:,0]; blk=(Y==16)&(col[:,1]==128)&(col[:,2]==128); vis=z['depth']>12; spk=o&~np.isin(sea,(1,12,15,20,21,22,23))
kc=lambda i:tuple(col[i]); kd=lambda i:(*col[i],int(z['dx'][i]),int(z['dy'][i]))
print('ORIGINAL SERIES, seasons with the voice')
test('A pure black',spk&blk,kc,code,sea); test('B dark (17 to 40), no dot visible',spk&(Y>16)&(Y<=40)&~vis,kc,code,sea)
for lo,hi in ((17,17),(18,20),(21,25),(26,40)): test(f'  B, brightness {lo} to {hi}',spk&(Y>=lo)&(Y<=hi)&~vis&~blk,kc,code,sea)
test('C dot visible, same place',spk&vis,kd,code,sea); test('D dot visible, any place (200 shuffles)',spk&vis,kc,code,sea,200)
for s in sorted(set(sea[spk])):
    m=spk&(sea==s); print(f'  season {s:2d}: {m.sum()} videos, pure black {np.sum(m&blk)} saying {len(set(ch[m&blk]))} sounds; ',end=''); test('C',m&vis,kd,code,sea)
print('SEASONS WITH ONE SOUND (silence), step 3d')
for s in (1,22,23):
    m=np.flatnonzero(o&(sea==s)); a,b=pairs([kc(i) for i in m],None,m); v=vis[a]&vis[b]; sp=v&(z['dx'][a]==z['dx'][b])&(z['dy'][a]==z['dy'][b])
    print(f"season {s}: {len(m)} videos, dot visible in {vis[m].sum()}, sound files {len({R[i]['audio_md5'] for i in m})}, different colours {len({kc(i) for i in m})}, pure black {blk[m].sum()}; pairs of one colour {len(a)}, both dots visible {v.sum()}, same place {sp.sum()} (luck {v.sum()/2500:.1f})")
    print('    exact RGB: different',len({tuple(np.rint(z['rgb'][i]).astype(int)) for i in m}),'brightness of videos',np.percentile(Y[m],[0,25,50,75,100]))
print('BRILL')
F=open(L).read().split('\n')[:-1]; row={r['youtube_id']:i for i,r in enumerate(R) if not o[i]}; yy,uu,vv=load(A); n=len(yy); assert n==len(F)
me=[row.get(os.path.basename(f).rsplit('.',1)[0][-11:],-1) for f in F]; ok=np.array(me)>=0; bc=np.array([ch[i] if i>=0 else '?' for i in me]); bcode=np.unique(bc,return_inverse=True)[1]
bk=np.rint(np.c_[np.median(yy.reshape(n,-1),1),np.median(uu.reshape(n,-1),1),np.median(vv.reshape(n,-1),1)]).astype(int); v,q,d,b=find(yy); cnt=np.bincount(v,minlength=n); one=np.zeros(n,int)
print(n,'videos, matched to a sound',ok.sum()); D=C.defaultdict(list); [D[i].append(p) for i,p in zip(v,q)]
bb=(bk[:,0]==16)&(bk[:,1]==128)&(bk[:,2]==128); K=lambda i:tuple(bk[i])
print('darkest backgrounds in BRILL (brightness: videos)',*[f'{x}: {np.sum(bk[:,0]==x)}' for x in range(16,24)]); test('pure black',ok&bb,K,bcode,one); test('all colours (200 shuffles)',ok,K,bcode,one,200); test('brightness 17 to 40',ok&(bk[:,0]>16)&(bk[:,0]<=40),K,bcode,one); test('brightness over 40',ok&(bk[:,0]>40),K,bcode,one)
def near_same(sel):
    m=np.flatnonzero(sel); a,b=pairs([K(i) for i in m],None,m); s=np.array([len(set(D[i])&set(D[j])) for i,j in zip(a,b)]) if len(a) else np.zeros(1); return len(a),np.bincount(s.astype(int))
print('pure black pairs by number of dot places shared',near_same(ok&bb)); print('dots found in pure black videos',np.bincount(cnt[bb]) if bb.any() else '')
def need(name,m,K,snd):
    s=set(); r=0
    for i in m: k=(K(i),snd[i]); r+=k in s; s.add(k)
    print(f'  {name:14s} {len(m):6d} videos, {r:6d} ({r/len(m)*100:.0f}%) repeat the colour and sound of an earlier one in the same series')
print('NEED: how many would be copies without dots (colours as decoded, so a little rounded)')
aud=np.array([hash(r['audio_md5']) for r in R])
for s in sorted(set(sea[o])): need(f'season {s}',np.flatnonzero(o&(sea==s)),kc,aud if s in (12,15,20,21) else code)
need('BRILL',np.flatnonzero(ok),K,bcode)
