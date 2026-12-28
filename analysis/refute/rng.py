"""R1. .NET Random written from the published algorithm (Knuth subtractive, as in .NET Framework reference source), against transcripts of 2016/2017 saved by the Wayback Machine."""
import re,json,math
from collections import Counter
M=2147483647
def i32(v): return (v+2**31)%2**32-2**31
def dotnet(seed,n):
    a=[0]*56; mj=161803398-abs(seed); a[55]=mj; mk=1
    for i in range(1,55):
        ii=21*i%55; a[ii]=mk; mk=mj-mk
        if mk<0: mk+=M
        mj=a[ii]
    for _ in range(4):
        for i in range(1,56):
            a[i]=i32(a[i]-a[1+(i+30)%55])
            if a[i]<0: a[i]+=M
    p,q,o=0,21,[]
    for _ in range(n):
        p=p%55+1; q=q%55+1; r=a[p]-a[q]
        if r==M: r-=1
        if r<0: r+=M
        a[p]=r; o.append(r)
    return o
assert dotnet(1,3)==[534011718,237820880,1002897798]
AL='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def test(name,txt,seed,n=36):
    g=dotnet(seed,len(txt)+60)
    for sh in (0,1):
        k=[(AL[int(g[i+sh]/M*n)],c) for i,c in enumerate(txt) if c in AL]
        print(f"{name:34s} shift {sh} known {len(k):6d} agree {sum(a==b for a,b in k):6d}  {sum(a==b for a,b in k)/len(k):.4%}")
W='sources/web-finds/tomasf.se/'
t=open(W+'20160626220952_nil_.html',errors='replace').read(); nil=re.search(r'break-all;">\s*([0-9A-Z\-]+)',t).group(1)
now=open('transcripts/nil.txt').read().strip(); print('NIL 2016 page length',len(nil),'| project file',len(now),'| differ at',sum(a!=b for a,b in zip(nil,now)))
print('  of the differing places, blank in 2016:',sum(a!=b and a=='-' for a,b in zip(nil,now)))
test('NIL, page saved June 2016',nil,205360484)
test('POINT, file saved June 2017',open(W+'20170629202018_POINT_transcription.txt').read().strip(),74861000)
S=dict(EL=292334500,RIA=194592234,LEE=260636531,CAB=223081250,MUL=306479546,NIL=205360484,DEPTH=27353390,POINT=74861000)
print('whole ticks of 15.625 ms:',{k:any(math.floor(j*15.625)==v for j in (int(v/15.625),int(v/15.625)+1)) for k,v in S.items()})
d=json.load(open('analysis/tweets/depth.json')); L={}
for w in d:
    m=re.search(r'DEPTH (\d+)',w.get('text') or w.get('full_text') or '')
    v=(w.get('extended_entities') or {}).get('media',[{}])[0].get('video_info',{}).get('duration_millis')
    if m and v: L[int(m.group(1))]=v
g=dotnet(S['DEPTH'],31000); f={k:int(g[k]/M*101) for k in L}
for lo,hi in ((0,6709),(6710,99999)):
    s={k for k in L if L[k]<2200 and lo<=k<=hi}; e={k for k in L if f[k]==11 and lo<=k<=hi}
    print(f'DEPTH {lo}-{hi}: tweets {sum(lo<=k<=hi for k in L)}, short {len(s)}, file 11 {len(e)}, both {len(s&e)}, lengths {Counter(L[k] for k in L if lo<=k<=hi).most_common(4)}')
