# decode the 28-byte import table of a Blueprint clip.
# usage: imports.py noise.pkl clip names_<clip>.txt imps.pkl [first record byte] [records]
# Record = ClassPackage(index,num) ClassName(index,num) Outer(int) ObjectName(index,num). Index numbers point into the name table (names_*.txt)
# whose first M entries were cut off; M is found by trying 0..60. Genuine import tables are sorted by class and path (imps.py), so the table is read
# as an increasing sequence of imports known from genuine files, weighted by how often they occur when their name is present, with 'unknown' allowed.
# CTRL=seed shuffles the order of the records as a control.
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,os,pickle,re,collections,numpy as np
A=PROJECT + '/analysis/season15/' if not os.path.exists('../ue4') else '../'
sys.path.insert(0,A+'ue4');pkl,k,nf,ip=sys.argv[1:5]
argv=sys.argv;sys.argv=['x',pkl];import clips as C;S=C.load()[k]*128;sys.argv=argv
enc,ch=C.CL[k];H=np.load('fir/fir_%s.npy'%k if os.path.exists('fir/fir_%s.npy'%k) else A+'ue4/firbase.npy')
names=[];end=0
for l in open(nf):
    m=re.match(r' *(\d+) +(\d+) (.*)',l)
    if m:
        p,L,t=int(m[1]),int(m[2]),m[3];unk=t.startswith('?');w=t.split()[0] if not unk else None;names.append((w,L));end=p+5+L
#
lev=(C.TAB[enc]*128) if enc!='s16' else None
NREC=int(argv[6]) if len(argv)>6 and argv[6]!='-' else 400
VAR=(0,8,16,17,20) # 17 stands for bytes 17-19, which are all FF or all 00. The high bytes of index numbers (0 or 1) are too faint to see;J=(len(H)-1)//2
J=(len(H)-1)//2
def fitrec(o,n,full=False):
    """least squares: only the bytes in VAR may differ from zero. returns residual sd, byte levels, their errors, residual per record"""
    T=28*n;pad=14*ch;col=[(28*i+q) for i in range(n) for q in VAR];ix={c:i for i,c in enumerate(col)}
    for i in range(n):ix[28*i+18]=ix[28*i+19]=ix[28*i+17]
    G=np.zeros((T,len(col)));y=S[o:o+T]-lev[0]*H.sum()
    for i in range(T):
        for j in range(-J,J+1):
            c=i-j*ch
            if c in ix:G[i,ix[c]]+=H[j+J]
    u,*_=np.linalg.lstsq(G,y,rcond=None);r=y-G@u;s2=(r**2).sum()/(T-len(col))
    if not full:return np.sqrt(s2)
    sd=np.sqrt(np.diag(np.linalg.inv(G.T@G)*s2)).reshape(n,len(VAR));return np.sqrt(s2),u.reshape(n,len(VAR))+lev[0],sd,np.sqrt((r.reshape(n,28)**2).mean(1))
if enc=='s16':sys.exit('s16: index bytes sit in the low half of the sample')
W0,W1=(end-6,end+34) if len(argv)<=5 or argv[5]=='-' else tuple(map(int,argv[5].split(':'))) if ':' in argv[5] else (int(argv[5])-1,int(argv[5])+2)
f=sorted((fitrec(q,14),q) for q in range(W0,W1));org=f[0][1]
print(k,enc,'names',len(names),'names end',end,'| import table starts',org,'residual %.1f; next best %s'%(f[0][0],[(round(float(a),1),b) for a,b in f[1:4]]))
if len(argv)<=6 or argv[6]=='-':
    n=6
    while n<450 and fitrec(org+28*(n-3),6)<1.6*f[0][0]:n+=1
    n+=0
else:n=NREC
s2,u,sd,rr=fitrec(org,n,True);sd=np.hypot(sd,2.5);print('records',n,'residual',round(float(s2),1),'typical error of a byte',np.median(sd).round(1),'last records residual',rr[-8:].round(1).tolist())
sf=lambda e,s:-.5*np.minimum((e/s)**2,40)
def ll(i,p,v):q=VAR.index(p);return sf(u[i,q]-lev[v&255],sd[i,q])
def lo(i,o):
    v=[(o>>(8*b))&255 for b in range(4)];return sum(sf(u[i,VAR.index(16)+b]-lev[v[b]],sd[i,VAR.index(16)+b]) for b in range(2))
nf_,CN,NM=pickle.load(open(ip,'rb'))
if os.environ.get('CTRL'):
    q=np.random.default_rng(int(os.environ['CTRL'])).permutation(n);u=u[q];sd=sd[q]
first=next(w for w,_ in names if w).lower();have={}
for i,(w,L) in enumerate(names):
    if w:have.setdefault(w,i)
known=lambda w:w in have or w.lower()<first
key=lambda c,p:(c+' '+p.replace('\t','.')).lower()
cand=[]
for (c,p),q in CN.items():
    parts=p.split('\t')
    if q<2 or not known(c) or not all(known(w) for w in parts):continue
    cut=[w for w in [c]+parts if w not in have]
    pr=(q+.3)/(NM[parts[-1]]+1.);pr=min(max(pr,1e-4),.97)
    if parts[-1] not in have:pr=min(pr,(q+.3)/(nf_+1.)*2)      # name itself unseen: need the import to be common
    if parts[0] not in have and parts[0][0]!='/':pr*=.2
    cand.append((key(c,p),c,p,np.log(min(pr,.97)/(1-min(pr,.97)))))
cand.sort();print('candidate imports',len(cand))
NC=len(cand);WILD=float(os.environ.get('WILD',-7))
def solve(M,outer=None):
    N=M+len(names);X=np.array([[ll(i,20,v) for v in range(N)] for i in range(n)]);Yc=np.array([[ll(i,8,v) for v in range(N)] for i in range(n)])
    cut20=X[:,:max(M,1)].max(1);cut8=Yc[:,:max(M,1)].max(1)
    E=np.zeros((n,NC))
    for j,(k_,c,p,pr) in enumerate(cand):
        w=p.split('\t')[-1];E[:,j]=pr+(X[:,have[w]+M] if w in have else cut20-1)+(Yc[:,have[c]+M] if c in have else cut8-1)
        if outer is not None:
            par=p.split('\t')[:-1]
            if not par:o=0
            else:o=outer.get('\t'.join(par))
            if o is not None:E[:,j]+=OUT_[:,o]
    # monotone path: best[i][j] = record i is candidate j ; wild records keep the last used candidate
    wild=np.array([X[i].max()+Yc[i].max() for i in range(n)])+WILD
    D=np.full(NC+1,-1e9);D[0]=0;bk=[]
    for i in range(n):
        cm=np.maximum.accumulate(D);arg=np.where(D==cm,np.arange(NC+1),0);arg=np.maximum.accumulate(arg)
        nd=np.full(NC+1,-1e9);nd[1:]=cm[:-1]+E[i];src=np.zeros(NC+1,int);src[1:]=arg[:-1]
        w=D+wild[i];t=w>nd;nd[t]=w[t];b=np.where(t,-1-np.arange(NC+1),src);bk.append(b);D=nd
    j=int(D.argmax());sc=D[j];o=[]
    for i in range(n-1,-1,-1):
        b=bk[i][j]
        if b<0:o.append(None)
        else:o.append(j-1);j=b
    return sc,o[::-1],X,Yc
OUT_=np.array([[lo(i,-q) for q in range(0,n+1)] for i in range(n)])
def full(M):
    sc,o,X,Yc=solve(M)
    for _ in range(3):
        om={cand[j][2]:i+1 for i,j in enumerate(o) if j is not None};sc,o,X,Yc=solve(M,om)
    return sc,o,X,Yc
Ms=range(0,61) if len(argv)<8 else [int(argv[7])]
sc=sorted(((solve(M)[0],M) for M in Ms),reverse=True);print('names cut off at the start, best:',[(M,round(float(s),1)) for s,M in sc[:5]],'median of all',round(float(np.median([s for s,_ in sc])),1))
r=max((full(M)[0],M) for _,M in sc[:6]);M=r[1];s,o,X,Yc=full(M);print('chosen',M,'score %.1f'%s,'records read',sum(j is not None for j in o),'of',n)
if not os.environ.get('CTRL'):
    N=M+len(names);nn=lambda v:(names[v-M][0] or '(unread name, %d letters)'%names[v-M][1]) if v>=M else '(name %d, cut off)'%v
    for i,j in enumerate(o):
        if j is not None:
            alt=max([-99]+[X[i,have[q[2].split('\t')[-1]]+M]+q[3] for l,q in enumerate(cand) if l!=j and q[2].split('\t')[-1] in have and cand[j][1]==q[1]]);w=cand[j][2].split('\t')[-1]
            print('%4d %-26s %-60s fit %.1f'%(-i-1,cand[j][1],cand[j][2].replace('\t','.'),(X[i,have[w]+M] if w in have else 0)))
        else:print('%4d ? class~%-24s name~%s'%(-i-1,nn(int(Yc[i].argmax())),', '.join(nn(int(v)) for v in np.argsort(-X[i])[:4])))
    pickle.dump((org,n,M,[None if j is None else cand[j][1:3] for j in o]),open(os.environ.get('OUT','/tmp')+'/imp_%s.pkl'%k,'wb'))
