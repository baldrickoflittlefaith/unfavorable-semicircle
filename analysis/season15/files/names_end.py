# decode a clip's name table: dec.py clip maxbytes [sigma] [first] ; known names from vocab.pkl, alphabetical order enforced
import sys,os,pickle,numpy as np,collections;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ue4')
import clips as C,os
C.H=np.load(os.environ.get('FIR',os.path.dirname(os.path.abspath(__file__))+'/../ue4/firbase.npy'))
k,mx=sys.argv[1],int(sys.argv[2]);SGS=[tuple(map(float,q.split(':'))) for q in sys.argv[3].split(',')]
def sig(p):return [v for a,v in SGS if p>=a][-1]
UP=float(sys.argv[4]) if len(sys.argv)>4 else 13.
C.CL['0ab']=('u8',2);enc,ch=C.CL[k];SC=128. if enc!='alaw' else 128.;S=((np.load('0ab.npy')-128)/128 if k=='0ab' else C.load()[k])[:mx+400]*SC;bps=2 if enc=='s16' else 1
nul_sd=max(5,S[:min(mx,len(S))].std());nul_m=S[:mx].mean()
T,voc=pickle.load(open(os.path.dirname(os.path.abspath(__file__))+'/../ue4/vocab.pkl','rb'))
fr=collections.Counter(n for t in T.values() if 380<=t[0]<=490 and 60<t[1] for n in t[4]);NF=sum(1 for t in T.values() if 380<=t[0]<=490 and 60<t[1])
import re
for n in list(voc):
    if re.match(r'(CallFunc|Temp|K2Node|SwitchInteger|Array)_',n) and voc[n]>=1:
        base=re.sub(r'(?<=[a-zA-Z])\d+$','',n)
        for q in ['']+list(range(2,31)):
            m=base+str(q)
            if m not in voc:voc[m]=2
            fr[m]=max(fr[m],.35*fr[n]/(1 if q=='' else 1+.15*q),.3)
if os.environ.get('SCR'):
    R_=np.random.default_rng(int(os.environ['SCR']));m_={}
    for n in list(voc):m_[n]=''.join(R_.permutation(list(n))) if n else n
    fr=collections.Counter({m_[n]:c for n,c in fr.items() if n in m_});voc={m_[n]:c for n,c in voc.items()}
V=[n for n,c in voc.items() if 1<=len(n)<=100 and all(32<=ord(x)<127 for x in n) and (c>1 or len(n)>=8)]
by=collections.defaultdict(list)
for n in V:by[len(n)].append(n)
PRE=8 # left pad bytes
def syn(M): # rows of bytes -> filtered
    if enc=='s16':
        X=(M[:,0::2].astype(int)+256*M[:,1::2].astype(int));X=((X+32768)%65536-32768)/32768.
    else:X=C.TAB[enc][M]
    X=X*SC;Y=np.zeros_like(X)
    for c in range(ch):
        q=X[:,c::ch];z=np.zeros_like(q);n=q.shape[1]
        for j in range(-12,13):
            if abs(j)>=n:continue
            if j>=0:z[:,j:]+=C.H[j+12]*q[:,:n-j]
            else:z[:,:j]+=C.H[j+12]*q[:,-j:]
        Y[:,c::ch]=z
    return Y
D={}
succ={}
for n in V:
    m=re.match(r'((?:CallFunc|Temp|K2Node)_.*[a-zA-Z])(\d+)$',n)
    if m:
        q=int(m.group(2));succ[n.lower()]=(m.group(1)+('' if q==2 else str(q-1))).lower()
for L,ns in by.items():
    for par in range(bps):
        a=np.array([list(b'neProper'[-(PRE-1+par):]) +[0]+[L+1,0,0,0]+list(n.encode())+[0,15,0,0,0,101,101,110]for n in ns],'u1')
        if par: pass
        if a.shape[1]%2:a=np.c_[a,np.full(len(ns),105,'u1')]
        lead=PRE+par if False else len(b'neProper'[-(PRE-1+par):])+1
        D[L,par]=(syn(a).astype('f4'),lead)
def pr(n):
    f=(fr[n]+.3)/NF
    if re.match(r'(CallFunc|Temp|K2Node)_',n) and voc[n]>=2 and fr[n]>2:f=max(f,.03)
    return .5+1.4*np.log(f)
pri={L:np.array([pr(n) for n in ns]) for L,ns in by.items()}
low={L:[n.lower() for n in ns] for L,ns in by.items()}
# unknown word: mean letters 105 with sd 17
UN={}
for L in range(1,101):
    for par in range(bps):
        lead=len(b'neProper'[-(PRE-1+par):])+1
        a=np.array([list(b'neProper'[-(PRE-1+par):])+[0]+[L+1,0,0,0]+[105]*L+[0,15,0,0,0,101,101,110]],'u1')
        if a.shape[1]%2:a=np.c_[a,[[105]]]
        UN[L,par]=(syn(a)[0],lead)
def nl(x):return -.5*((x-nul_m)/nul_sd)**2-np.log(nul_sd)
usd=np.std([C.TAB[enc][ord(c)]*SC for n in V[:3000] for c in n]) if enc!='s16' else 14.

NL=nl(S)
def cands(p):
    """p = byte offset of length field; yields (nextp, name or None, score gain)"""
    out=[];sg=sig(p);us=np.hypot(sg,usd)
    # byte range scored: p .. p+4+L+1 ; sample idx
    for L in by.keys()|set(range(1,101)):
        e=p+5+L
        if e>mx:continue
        par=p%2 if bps==2 else 0
        # choose lead parity so that byte p sits at even/odd col
        for q in range(bps):
            if (L,q) in D and (D[L,q][1]-p)%bps==0:break
        else:
            q=[q for q in range(bps) if (UN[1,q][1]-p)%bps==0][0]
        lead=UN[L,q][1]
        if bps==1:i0,i1,c0=p,e,lead
        else:i0=(p+1)//2;i1=e//2;c0=(lead+(p%2))//2
        x=S[i0:i1];n0=NL[i0:i1].sum()
        u=UN[L,q][0][c0:c0+i1-i0]
        sd=np.full(i1-i0,sg);a=(4+bps-1)//bps;sd[a:len(sd)-1]=us
        out.append((e,None,(-.5*((x-u)/sd)**2-np.log(sd)).sum()-n0-UP))
        if (L,q) in D:
            Y=D[L,q][0][:,c0:c0+i1-i0];r=(-.5*((Y-x)/sg)**2).sum(1)-len(x)*np.log(sg)-n0+pri[L]
            for i in np.argsort(-r)[:25]:
                if r[i]>-5:out.append((e,(by[L][i],low[L][i],float(np.sqrt(((Y[i]-x)**2).mean()))),float(r[i])))
    return out
st=collections.defaultdict(dict)
for p in range(0,90):st[p]['']=(0.-3,None)
bestend=(-1e9,None);memo={}
top=0
for p in range(mx):
    if p not in st:continue
    cur=sorted(st[p].items(),key=lambda t:-t[1][0])[:250]
    m=cur[0][1][0]
    if m>bestend[0]:bestend=(m,(p,cur[0][0]))
    if m<bestend[0]-(1e9 if os.environ.get('END') else 250):continue
    cs=cands(p);cs.sort(key=lambda t:-t[2])
    for e,w,g in cs[:300]:
        for key,(sc,_) in cur:
            if w is None:k2=key
            elif w[1]<=key:continue
            else:k2=w[1]
            v=sc+g
            if w is not None and w[1] in succ:
                v+= 5. if key==succ[w[1]] else (-3. if not key.startswith('callfunc') or True else 0)
            if k2 not in st[e] or st[e][k2][0]<v:st[e][k2]=(v,(p,key,w))
FE=int(os.environ.get('END',0))
if FE:
    kk=max(st[FE],key=lambda q:st[FE][q][0]);bestend=(st[FE][kk][0],(FE,kk))   # the table must end where the import table starts
p,key=bestend[1];out=[]
while True:
    sc,b=st[p][key]
    if b is None:break
    out.append((b[0],p-b[0]-5,b[2]));p,key=b[0],b[1]
out=out[::-1];print(k,'LLR %.0f'%bestend[0],'table ends at byte',bestend[1][0],'names',len(out),'known',sum(w is not None for *_,w in out))
os.environ.get('SCR') or pickle.dump(out,open('/dev/null','wb'))
for p,L,w in out:
    if w:print('%5d %2d %-45s %.1f'%(p,L,w[0],w[2]))
    else:
        r=S[p+4:p+4+L]+(128 if enc=='u8' else 0) if enc in('u8','s8') else []
        print('%5d %2d %s'%(p,L,'?   '+''.join(chr(int(v)&127) if 32<=int(v)<127 else '.' for v in r)))
