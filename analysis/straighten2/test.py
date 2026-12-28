"""test.py run NET | table : the frozen method on the test cases, beside the present programs (baseline.py)"""
from cases import *
from baseline import jobs
if sys.argv[1]=='run':
    from method import *; import time; net=getnet(sys.argv[2]); os.makedirs(T2+'/new',exist_ok=True)
    for k,x,t in jobs():
        f=f'{T2}/new/{k}.npz'
        if os.path.exists(f): continue
        s=time.time(); p,A,d=everything(net,x,100); np.savez_compressed(f,pos=p,cer=certainty(p,A,100),x=x,true=t,samples=d['samples']); print(k,'%.0fs'%(time.time()-s),flush=True)
else:
    N='/'+(sys.argv[2] if len(sys.argv)>2 else 'new')+'/';     T=[]; print('case loss | pairs within 0/1/3 (recall within 1), empty places against true: new method; present new program; present old program | expected right')
    for f in sorted(os.listdir(T2+N)):
        k,nm,l=f[:-4].split('-'); a=np.load(T2+N+f); b=np.load(T2+'/base/'+f); assert (a['true']==b['true']).all(); s=[score(v,a['true'],100) for v in (a['pos'],b['new'],b['old'])]; e=np.nanmean(a['cer']); T.append((k,float(l),e)+tuple(s))
        print(k,nm,l,'|',' ; '.join('%.2f/%.2f/%.2f (%.2f) %d/%d'%tuple(v) for v in s),'| %.2f'%e)
    print('\nMEANS. group loss cases | pairs within 1 (recall): new method, new program, old program | new method better than both in | within 3 | expected right')
    for k in ('test','brill','clock4'):
        for l in (.1,.2,.35):
            v=[t for t in T if t[0]==k and t[1]==l]
            if v: m=np.array([t[3:] for t in v]).mean(0); print(k,l,len(v),'|',' '.join('%.3f (%.3f)'%(m[i][1],m[i][3]) for i in range(3)),'| %d of %d'%(sum(t[3][1]>max(t[4][1],t[5][1]) for t in v),len(v)),'| '+' '.join('%.3f'%m[i][2] for i in range(3)),'| %.3f'%np.mean([t[2] for t in v]))
