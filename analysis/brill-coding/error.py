"""PY -B error.py TMP > error.txt : step 6, the labelled controls. Flat backgrounds with ten random red-green-blue dots, made here, coded like each sort of file by ../brill-dots/simulate.py, and compared with the truth"""
import sys,csv,subprocess,os,numpy as np
T=sys.argv[1]+'/'; g=np.random.default_rng(5); m=np.concatenate([np.load(T+f'b{k}.npz')['m'] for k in (0,1)]); i=np.concatenate([np.load(T+f'b{k}.npz')['i'] for k in (0,1)]); m=m[np.argsort(i)]
num=np.array([int(l.split('\t')[0]) for l in open(T+'brill.tsv').read().split('\n') if l]); qp={r['path']:r['qp'] for r in csv.DictReader(open(T+'all.tsv',encoding='utf-8'),delimiter='\t')}; q=np.array([int(qp[f] or -1) for f in open(T+'brill.txt').read().split('\n') if f])
late=np.flatnonzero((num>21001)&(q>0)); pick=np.sort(g.choice(late,1500,replace=False)); y=np.median(m[:,:2500],1); early=np.flatnonzero(num<21002)
near=[early[np.argsort(np.abs(y[early]-y[p])+g.random(len(early)))[g.integers(0,50)]] for p in pick]
V=m[pick]; np.savez(T+'truth.npz',m=V); np.savez(T+'q18.npz',pick=pick,qp=np.stack([q[near]]*2,1)); np.savez(T+'q160.npz',pick=pick,qp=np.stack([q[pick]]*2,1))
Y=lambda c:16+219/255*(c@np.array([.299,.587,.114])); U=lambda c:128+224/255*(c@np.array([-.168736,-.331264,.5])); W=lambda c:128+224/255*(c@np.array([.5,-.418688,-.081312]))
def back(b): y,u,v=(b[0]-16)*255/219,(b[1]-128)*255/224,(b[2]-128)*255/224; return np.rint(np.clip([y+1.402*v,y-.344136*u-.714136*v,y+1.772*u],0,255))
print('error in levels: middle / 90%'); 
for name,z,env in (('up to 21001 (format 18, Constrained Baseline)','q18',{'SECOND':':trellis=0:deadzone-intra=32:deadzone-inter=32'}),('from 21002 (picture-only copy, Main)','q160',{'PROFILE':'main'})):
    subprocess.run([sys.executable,'-B','../brill-dots/simulate.py',T+'truth.npz',T+z+'.npz','rgb',T+'sim'+z+'.npz','10','99'],env={**os.environ,**env},check=True,stdout=subprocess.DEVNULL)
    s=np.load(T+'sim'+z+'.npz'); M=s['m']/100.; bg=np.array([back(b) for b in s['bg']]); tr=np.stack([Y(bg),U(bg),W(bg)],1); got=np.stack([np.median(M[:,:2500],1),np.median(M[:,2500:3125],1),np.median(M[:,3125:],1)],1)
    f=lambda e:'%.2f / %.2f'%(np.median(np.abs(e)),np.quantile(np.abs(e),.9)); print(name,'| backgrounds, Y U V |',*[f(got[:,k]-tr[:,k]) for k in range(3)],sep=' | ')
    v=np.repeat(np.arange(len(M)),s['n']); p,c=s['place'],s['rgb'].astype(float); key=v*2500+p; last=np.append(key[1:]!=key[:-1],True); _,first=np.unique(key[::-1],return_index=True); keep=len(key)-1-first   # where two dots share a place the later one shows
    v,p,c=v[keep],p[keep],c[keep]; blk=v*625+(p//50//2)*25+p%50//2; u,ct=np.unique(blk,return_counts=True); one=np.isin(blk,u[ct==1]); v,p,c,blk=v[one],p[one],c[one],blk[one]
    e=M[v,p]-Y(c); du,dv=(U(c)-tr[v,1])/4,(W(c)-tr[v,2])/4; gu,gv=M[v,2500+blk%625]-got[v,1],M[v,3125+blk%625]-got[v,2]; print('   dots, brightness error',f(e),'mean %.1f'%e.mean(),'| colour of the dot\'s 2 x 2 block, U V',f(gu-du),f(gv-dv),'| true size of that colour, middle %.1f'%np.median(np.hypot(du,dv)),'| slope of saved on true colour, U V %.2f %.2f'%((gu*du).sum()/(du**2).sum(),(gv*dv).sum()/(dv**2).sum()),'| dots',len(v))
    st=(Y(c)>=110)&(got[v,0]<=90); print('   strong dots with no colour left (both under 1.5 levels): %.1f%%'%(100*((np.abs(gu)<1.5)&(np.abs(gv)<1.5))[st].mean()),'of',st.sum())
sys.path.insert(0,'../brill-dots'); from dots import find
A=m.astype(np.float32)/100; Yv=A[:,:2500].reshape(-1,50,50); v,p,d,b=find(Yv); s=(b[v]<=90)&(d+b[v]>=110); v,p=v[s],p[s]; k=(p//50//2)*25+p%50//2; mu,mw=np.median(A[:,2500:3125],1),np.median(A[:,3125:],1); no=(np.abs(A[v,2500+k]-mu[v])<1.5)&(np.abs(A[v,3125+k]-mw[v])<1.5)
print('real strong dots with no colour left: up to 21001 %.1f%%, from 21002 %.1f%%'%tuple(100*no[x].mean() for x in (num[v]<21002,num[v]>21001)))
