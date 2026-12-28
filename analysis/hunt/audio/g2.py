exec(open('d6.py').read().split("if __name__")[0])
for k in['f47ccf3f','5e1085c4','6c5ca3fd']:
    s=g(k)['a'][:,0]
    best=None
    for o in range(1600-160,1600+160,8):
        n=(len(s)-o)//160; f=s[o:o+n*160].reshape(-1,160)[:,24:136]
        D=np.sqrt(((f[1:]-f[:-1])**2).mean(1)); 
        t=(D<.04).mean()
        if best is None or t>best[0]:best=(t,o,D,f)
    t,o,D,f=best;n=len(f)
    sil=np.nonzero(f.std(1)>.02)[0][0]
    ch=np.nonzero(D>.12)[0]; runs=np.diff(ch)
    print(k,'offset',o,'frames',n,'leading silent frames',sil,'changes',len(ch),'rate 1/%.1f'%((n-sil)/len(ch)),'runs mean',runs.mean() if len(runs) else '', 'std',runs.std() if len(runs) else '')
    print('  d hist',np.histogram(D,[0,.01,.02,.03,.04,.06,.1,.2,.5,1,3])[0],'runs hist 1..16',[int((runs==j).sum()) for j in range(1,17)],'expected n/16*(15/16)^k',[round(len(runs)/16*(15/16)**j) for j in range(8)], 'max',runs.max() if len(runs) else '')
