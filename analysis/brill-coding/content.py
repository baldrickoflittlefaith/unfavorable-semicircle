"""PY -B content.py TMP > content.txt : step 4. The eight measures on 1,000 videos each side of 21001/21002 and of five other fixed splits. TMP holds b0.npz, b1.npz (decode.py), brill.tsv, and last.npz, webm.npz for the last hundred videos"""
import sys,numpy as np
sys.path.insert(0,'../brill-dots'); from dots import find
T=sys.argv[1]+'/'; z=[np.load(T+f'b{k}.npz') for k in (0,1)]; n=sum(len(x['i']) for x in z); m=np.zeros((n,3750),np.uint16); s=np.zeros((n,5),np.float32)
for x in z: m[x['i']]=x['m']; s[x['i']]=x['s']
R=[l.split('\t') for l in open(T+'brill.tsv').read().split('\n') if l]; num=np.array([int(r[0]) for r in R]); ch=np.array([r[1] for r in R])
def features(m):
    M=m.astype(np.float32)/100; v,_,_,b=find(M[:,:2500].reshape(-1,50,50)); return np.stack([np.bincount(v,minlength=len(M)),b,np.median(M[:,2500:3125],1),np.median(M[:,3125:],1)],1)
F=features(m); print('files decoded',n,'without picture',(m.max(1)==0).sum(),'without sound',np.isnan(s[:,0]).sum())
names=['dots found','background brightness','spread of brightness','background U','background V','sound length, s','loudness, dB, by letter','quietest 50 ms, dB, by letter','clip start, s, by letter']
def letter(a,b,k):
    d=[np.nanmean(s[b[ch[b]==c],k])-np.nanmean(s[a[ch[a]==c],k]) for c in np.unique(ch)]; return np.nanmean(d),np.nanmax(np.abs(d))
O=[]; print('\nsplit after',*names,sep=' | ')
for cut in (21001,4500,8500,12500,16500,25000):
    a=np.flatnonzero(num<=cut)[-1000:]; b=np.flatnonzero(num>cut)[:1000]
    A=lambda k:(F[a,k].mean(),F[b,k].mean()); r=[A(0),A(1),(F[a,1].std(),F[b,1].std()),A(2),A(3),(s[a,0].mean(),s[b,0].mean())]; q=[letter(a,b,k) for k in (1,2,3)]
    O.append([y-x for x,y in r]+[x for x,_ in q]); print(cut,*['%.2f to %.2f'%x if i!=5 else '%.4f to %.4f'%x for i,x in enumerate(r)],*['%+.3f (largest letter %.3f)'%x for x in q],sep=' | ')
O=np.array(O); big=np.abs(O[1:]).max(0); print('\nmeasure | change at 21001 | largest of the other five | times')
for i,k in enumerate(names): print(k,'%+.4f'%O[0,i],'%.4f'%big[i],'%.1f'%(abs(O[0,i])/max(big[i],1e-9)),'CHANGES' if abs(O[0,i])>3*big[i] else '',sep=' | ')
print('\nsd of loudness inside one letter, before and after:',[round(float(np.mean([s[(ch==c)&q,1].std() for c in np.unique(ch)])),3) for q in (num<21002,num>21001)])
# last hundred, posted 9 March 2016: two copies of the same uploads (format 18 and VP8), beside the two parts
L={}
for l in open('../../transcripts/brill-second-channel.csv',encoding='utf-8').read().split('\n')[1:]:
    q=l.split(',')
    if len(q)>2: L[int("".join(c for c in q[0] if c.isdigit()))]=q[2]
for f,t in (('last','format 18'),('webm','VP8')):
    x=np.load(T+f+'.npz'); G=features(x['m']); N=[int(q) for q in open(T+f+'.num').read().split()]; k=np.array([L.get(q,'') for q in N]); d=[]
    for part in (num<21002,num>21001): d.append(np.nanmean([[x['s'][i,j]-np.nanmean(s[part&(ch==k[i]),j]) for j in (1,2,3)] for i in range(len(N)) if (ch==k[i]).any()],0).round(3))
    print('last hundred,',t,len(N),'files: dots %.2f'%G[:,0].mean(),'sound %.4f s'%np.nanmean(x['s'][:,0]),'loudness, quietest, start against same letter before 21002',d[0],'and after',d[1])
    e=[np.mean([F[p,0][np.argsort(np.abs(F[p,1]-y))[:50]].mean() for y in G[:,1]]) for p in (np.flatnonzero(num<21002),np.flatnonzero(num>21001))]; print('   dots expected at the same background brightness: from files before 21002 %.2f, after %.2f'%tuple(e))
q=(F[:,1]>=20)&(F[:,1]<=60); print('dots found at backgrounds 20 to 60: before %.2f, after %.2f'%(F[q&(num<21002),0].mean(),F[q&(num>21001),0].mean()))
