import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.dirname(os.path.abspath(__file__))+'/sweep.py').read().split('t0=time.time()')[0])
def sh2(x,lab,fam,full=False):
    if len(x)<12: return
    for k in range(36): tryit((x+k)%36,U36,f'{lab}+{k}',fam); tryit((k-x)%36,U36,f'{lab} rev{k}',fam)
    y=x[x<26]
    for k in range(26): tryit((y+k)%26,U26,f'{lab} let+{k}',fam); tryit((k-y)%26,U26,f'{lab} letrev{k}',fam)
code=lambda s:np.array([AL.index(c) for c in s if c in AL],int)
for n,L in A.items():
    raw=''.join(r['c'] for r in L); x=code(raw)
    # E: every nth, and written in rows, read by columns (both directions covered by reverse alphabets? no: reverse stream too)
    for w in range(2,251):
        if w*6>len(x): break
        if n!='all' or w<=60:
            cols=np.concatenate([x[p::w] for p in range(w)]); sh2(cols,f'{n} cols{w}','E columns'); sh2(cols[::-1],f'{n} cols{w} back','E columns')
            m=len(x)//w*w; g=x[:m].reshape(-1,w).copy(); g[1::2]=g[1::2,::-1]; sh2(g.ravel(),f'{n} snake{w}','F snake rows'); sh2(g.T.ravel(),f'{n} snakecol{w}','F snake rows')
            g=x[:m].reshape(-1,w); d=np.concatenate([np.diagonal(g,k) for k in range(-g.shape[0]+1,w)]); sh2(d,f'{n} diag{w}','G diagonals')
    # H: k-th character after / before each full-alphabet video
    P=[i for i,c in enumerate(raw) if c=='*']
    for k in list(range(1,41))+list(range(-40,0)):
        s=''.join(raw[p+k] for p in P if 0<=p+k<len(raw)); sh2(code(s),f'{n} star{k:+d}','H rel. to A..9 videos')
    # I: each segment between A..9 videos: autokey/differences; index by segment length
    seg=raw.split('*'); 
    if len(seg)>12:
        ln=np.array([len(s) for s in seg]); sh2(ln%36,f'{n} segment lengths','I segment lengths'); 
        for k in range(36):
            sh2(np.array([AL.index(s[k%len(s)]) for s in seg if s]),f'{n} seg first+{k}','I'); 
    # J: running difference/sum, autokey lag 1..40
    for l in range(1,41):
        if len(x)>l+12:
            sh2((x[l:]-x[:-l])%36,f'{n} diff{l}','J differences'); sh2((x[l:]+x[:-l])%36,f'{n} sum{l}','J differences')
    c=np.cumsum(x)%36; sh2(c,f'{n} cumsum','J differences')
    alt=x.copy(); alt[1::2]=-alt[1::2]; sh2(np.cumsum(alt)%36,f'{n} altcumsum','J differences')
    # K: progressive shift (i*k), index squares, title and colour as key
    i=np.arange(len(x))
    for k in range(1,36): sh2((x+i*k)%36,f'{n} prog{k}','K progressive')
    Q=[r for r in L if r['c'] in AL]
    for nm,f_ in dict(num=lambda r:int(r['number']),dsum=lambda r:sum(map(int,r['number'])),first=lambda r:int(r['number'][0]),last2=lambda r:int(r['number'][-2:]),len=lambda r:len(r['number']),R=lambda r:r['rgb'][0],G=lambda r:r['rgb'][1],B=lambda r:r['rgb'][2],sumrgb=lambda r:sum(r['rgb']),sec=lambda r:r['t']%60,min_=lambda r:r['t']//60%60,hr=lambda r:r['t']//3600%24,scaled=lambda r:int(r['number'])*36//10**6,Rs=lambda r:r['rgb'][0]*36//256,Gs=lambda r:r['rgb'][1]*36//256,Bs=lambda r:r['rgb'][2]*36//256,idc=lambda r:sum(map(ord,r['youtube_id']))).items():
        k=np.array([f_(r) for r in Q]); sh2((x+k)%36,f'{n} +{nm}','L video attribute as key'); sh2((x-k)%36,f'{n} -{nm}','L video attribute as key')
    # M: gaps: characters before / after gaps over thresholds
    if n not in('small',):
        for thr in(20,30,45,60,90,120,200,300,600,1800):
            g=[j for j in range(1,len(L)) if L[j]['t']-L[j-1]['t']>thr]
            for o in(-3,-2,-1,0,1,2): sh2(code(''.join(raw[j+o] for j in g if 0<=j+o<len(raw))),f'{n} gap>{thr} {o:+d}','M around pauses')
    print(n,N,flush=True)
top.sort(reverse=True)
json.dump(dict(N=N,fam=perfam,top=top[:200]),open(S+f'creator/sweep2.json','w'))
print(N,dict(perfam))
for t in top[:12]: print('E=%.3g'%(np.exp(-t[0])*N),t)
