"""python3 -I pairs.py WORK: best score of each pair, and the offsets that many chunks agree on."""
import sys,numpy as np; from collections import defaultdict
w=sys.argv[1]; R=11025
z=[np.load(f'{w}/s{k}.npz') for k in 'AB']; names=z[0]['names']; r=np.concatenate([a['rows'] for a in z])
s,c,a,d,t,tc,j,v=r.T; name=lambda i:names[int(i)]
ctrl=t>=12; sid={n:i for i,n in enumerate([0,1,2,4,5,6,9,14,15,16,18,19])}; si=np.array([sid[int(q)] for q in s])
print('chunks used',len(np.unique(np.stack([s,c,a]),axis=1).T),'comparisons',len(np.unique(np.stack([s,c,a,d,t,tc]),axis=1).T))
print('CONTROL best per soundtrack (score, BELT source, chan, sec, dir)')
for k in range(12,24):
    m=np.where(t==k)[0]; b=m[np.abs(v[m]).argmax()]; print(f'  {name(k):28s} {v[b]:+.3f} BELT{int(s[b])} ch{int(c[b])}->{int(tc[b])} {a[b]/R:.1f}s->{j[b]/R:.1f}s dir{int(d[b])}  max fwd {np.abs(v[m][d[m]==1]).max():.3f} rev {np.abs(v[m][d[m]==-1]).max():.3f}')
cm=np.abs(v[ctrl]); print('control max',cm.max(),'quantiles 99,99.9 of best-per-comparison',np.quantile(cm,[.99,.999]))
for nm,m in (('BELT-BELT other, reversed',(~ctrl)&(si!=t)&(d==-1)),('BELT-BELT other, upside down fwd',(~ctrl)&(si!=t)&(d==1)&(v<0)),('fwd',(~ctrl)&(si!=t)&(d==1)&(v>0))):
    b=np.where(m)[0]; b=b[np.abs(v[b]).argsort()[::-1][:4]]; print(nm,[(f'{v[q]:+.3f}',int(s[q]),int(c[q]),round(a[q]/R,1),name(t[q]),int(tc[q]),round(j[q]/R,1)) for q in b])
TH=0.9
print('PAIRS: chunks>=%.1f at agreeing offsets (within 3 samples at 11025). offset = start of target in source time, 44.1k samples'%TH)
for x in range(12):
    for y in range(12):
        m=(si==x)&(t==y)&(d==1)&(v>=TH)&(c==tc)&~((x==y)&(np.abs(j-a)<300))
        if not m.any(): 
            m2=(si==x)&(t==y)&(d==1)&~((x==y)&(np.abs(j-a)<300)); print(f'{name(x)}->{name(y)}: none, best {np.abs(v[m2]).max():.3f}'); continue
        off=np.sort((a-j)[m]); g=np.split(off,np.where(np.diff(off)>3)[0]+1); g=sorted(g,key=len)[::-1]
        print(f'{name(x)}->{name(y)}: {m.sum()} hits;',', '.join(f'{np.median(q)*4:.0f} ({np.median(q)/R:.2f}s) x{len(q)}' for q in g[:5]))
