exec(open('d6.py').read().split("if __name__")[0])
for k in['f47ccf3f','5e1085c4','6c5ca3fd']:
    s=g(k)['a'][:,0]
    # alignment: offset minimising diff inside repeats
    n=len(s)//160-2
    dif=np.abs(s[160:]-s[:-160]);
    pr=[ (dif[o:][:n*160].reshape(-1,160).mean(1)<.03).mean() for o in range(160)]
    o=int(np.argmax(pr));f=s[o:o+n*160].reshape(-1,160)
    c=np.array([np.corrcoef(f[i],f[i+1])[0,1] if f[i].std()>.01 and f[i+1].std()>.01 else np.nan for i in range(n-1)])
    print(k,'offset',o,o%160,'frames',n,'frac repeat',round(pr[o],3),'corr quantiles',np.nanpercentile(c,[5,25,50,75,95]).round(3), 'frac>.98',np.nanmean(c>.98).round(3))
    r=c>.97; runs=[];q=1
    for v in r:
        if v:q+=1
        else:runs.append(q);q=1
    runs=np.array(runs);print('   distinct frames',len(runs),'mean run',runs.mean().round(2),'top runs',np.sort(runs)[-10:], 'P(run) 1..8',[round(float((runs==j).mean()),3) for j in range(1,9)])
