"""python3 -B twitter.py PROJECT > twitter.txt : step 3c. Pairs of Twitter clips with the same colour and the same sound against 1,000 shuffles, and how many are the same bit for bit
(all frames, and the sound track as stored). Then the two black videos of season 22."""
import sys,csv,re,glob,os,gzip,subprocess,numpy as np,collections as C
from concurrent.futures import ThreadPoolExecutor
P=sys.argv[1]; g=np.random.default_rng(1); A=P+'/archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/'
def sums(f):
    t=subprocess.run(['ffmpeg','-nostdin','-v','error','-threads','1','-i','file:'+f,'-map','0:v:0','-map','0:a:0?','-c:v','rawvideo','-c:a','copy','-f','streamhash','-hash','md5','-'],capture_output=True,text=True).stdout.split(); return (t[-4],t[-1])   # frames, sound
for k,fold,tr in (('April','April 10 Twitter series','april-10'),('EL','EL series','el'),('RIA','RIA series','ria'),('LEE','LEE series','lee'),('NIL','NIL series','nil'),('POINT','POINT series','point')):
    z=np.load(P+f'/analysis/blends/data/clips-{k}.npz'); T={r['file']:r['transcript'] for r in csv.DictReader(open(P+f'/transcripts/twitter/{tr}.csv'))}
    st=[str(s) for s in z['stem']]; nm=[s if s in T else s+'.mp4' if s+'.mp4' in T else None for s in st]; ok=[i for i,x in enumerate(nm) if x]
    col=[tuple(np.rint(z['whole'][i]).astype(int)) for i in ok]; s=np.unique([T[nm[i]] for i in ok],return_inverse=True)[1]; G=C.defaultdict(list); [G[c].append(i) for i,c in enumerate(col)]
    a=[];b=[]
    for v in G.values():
        i,j=np.triu_indices(len(v),1); a+=list(np.array(v)[i]); b+=list(np.array(v)[j])
    a=np.array(a,int); b=np.array(b,int); same=s[a]==s[b]; sh=[(w:=g.permutation(s),(w[a]==w[b]).sum())[1] for _ in range(1000)]
    al=sorted({*a[same],*b[same]}); more='' if len(al)<=600 else f' (first 600 of {len(al)} clips only)'; al=al[:600]
    with ThreadPoolExecutor(2) as p: H=dict(zip(al,p.map(lambda i:sums(A+fold+'/'+nm[ok[i]]),al)))
    q=[(i,j) for i,j in zip(a[same],b[same]) if i in H and j in H]; pic=sum(H[i][0]==H[j][0] for i,j in q); both=sum(H[i]==H[j] for i,j in q)
    print(f'{k:6s} {len(ok)} of {len(st)} clips matched to a sound; pairs of one colour {len(a)}, same sound too {same.sum()}, luck {np.mean(sh):.1f} ({np.percentile(sh,.5):.0f} to {np.percentile(sh,99.5):.0f}); of {len(q)} such pairs decoded{more}: same picture {pic}, same picture and sound track bit for bit {both}',flush=True)
z=np.load(P+'/analysis/layout/tab.npz',allow_pickle=True); R=list(csv.DictReader(gzip.open(P+'/analysis/hunt/kept/videos-first-version.csv.gz','rt',encoding='utf-8'))); G=C.defaultdict(list)
for i in np.flatnonzero(z['season']==22): G[sums(R[i]['path'])].append((R[i]['title'],R[i]['time_utc_epoch'],round(float(z['y'][i]),1)))
for v in G.values():
    if len(v)>1: print('season 22, identical bit for bit:',v)
