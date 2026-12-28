"""PY -B survive.py TMP > survive.txt : step 6 on real files. How much colour strong dots keep in each sort of file, and how far two copies of the same 99 uploads (format 18 and VP8) differ. After error.py"""
import sys,numpy as np
sys.path.insert(0,'../brill-dots'); from dots import find
T=sys.argv[1]+'/'; m=np.concatenate([np.load(T+f'b{k}.npz')['m'] for k in (0,1)]); i=np.concatenate([np.load(T+f'b{k}.npz')['i'] for k in (0,1)]); m=m[np.argsort(i)]; num=np.array([int(l.split('\t')[0]) for l in open(T+'brill.tsv').read().split('\n') if l])
def strong(m):
    A=m.astype(np.float32)/100; v,p,d,b=find(A[:,:2500].reshape(-1,50,50)); s=(b[v]<=90)&(d+b[v]>=110); v,p=v[s],p[s]; k=(p//50//2)*25+p%50//2; return np.hypot(A[v,2500+k]-np.median(A[:,2500:3125],1)[v],A[v,3125+k]-np.median(A[:,3125:],1)[v])
print('strong dots: strength of the colour where they lie, against the background, in levels')
for t,x in (('real, up to 21001',m[num<21002]),('real, from 21002',m[num>21001]),('last hundred, format 18',np.load(T+'last.npz')['m']),('last hundred, VP8',np.load(T+'webm.npz')['m']),('control, coded as before',np.load(T+'simq18.npz')['m']),('control, coded as after',np.load(T+'simq160.npz')['m'])):
    h=strong(x); print(' ',t,'| dots',len(h),'| mean %.2f, middle %.2f, under 2 levels %.1f%%'%(h.mean(),np.median(h),100*(h<2).mean()))
s=np.load(T+'simq160.npz'); c=s['rgb'].astype(float); v=np.repeat(np.arange(len(s['n'])),s['n']); b=s['m'][:,:2500]/100.; y=16+219/255*(c@np.array([.299,.587,.114])); q=(y>=110)&(np.median(b,1)[v]<=90); tr=np.load(T+'truth.npz')['m']/100.
u=(128+224/255*(c@np.array([-.168736,-.331264,.5]))-np.median(tr[:,2500:3125],1)[v])/4; w=(128+224/255*(c@np.array([.5,-.418688,-.081312]))-np.median(tr[:,3125:],1)[v])/4; h=np.hypot(u,w)[q]; print('  the same control before coding | mean %.2f, middle %.2f, under 2 levels %.1f%%'%(h.mean(),np.median(h),100*(h<2).mean()))
a,b=[np.load(T+f+'.npz')['m'].astype(np.float32)/100 for f in ('last','webm')]; na,nb=[[int(x) for x in open(T+f+'.num').read().split()] for f in ('last','webm')]; j=[na.index(n) for n in nb]; a=a[j]; f=lambda e:'%.2f / %.2f'%(np.median(np.abs(e)),np.quantile(np.abs(e),.9))
g=lambda x:[np.median(x[:,s],1) for s in (slice(0,2500),slice(2500,3125),slice(3125,3750))]; print('two copies of the same',len(nb),'uploads, difference, middle / 90%: backgrounds Y U V |',*[f(p-q) for p,q in zip(g(a),g(b))])
