# fit of vocab names to the mean of listed slots: grp.py clip lenbase p1 p2 ...
import sys,pickle,re,numpy as np;sys.path.insert(0,'.')
import clips as C
k=sys.argv[1];P=list(map(int,sys.argv[3:]));L=int(sys.argv[2]);enc,ch=C.CL[k];C.H=np.load('firbase.npy');S=C.load()[k]*128
T,voc=pickle.load(open('vocab.pkl','rb'))
V=set(voc)|{re.sub(r'\d+$','',v) for v in voc if re.match(r'(CallFunc|Temp|K2Node)_',v)}
V=[v for v in V if len(v)==L and v.isascii()]
def sy(v):
    b=b'abcdefghijklmnopqrstuvwxyzab\0'+bytes([L+1,0,0,0])+v.encode()+b'2\0\x10\0\0\0abcdefghijklmnopqrstuvwxyzabcd'
    return C.synth(b[:len(b)//2*2],enc,ch)[33:33+L-1]
Y=np.array([sy(v) for v in V])*128
X=np.array([S[p+4:p+4+L-1] for p in P]);m=X.mean(0)
e=np.sqrt(((Y-m)**2).mean(1));print(L,P,'expected mean err %.1f'%(np.sqrt(X.var(0,ddof=1).mean()/len(P)) if len(P)>1 else 0))
for i in np.argsort(e)[:4]:print('   %.1f %s'%(e[i],V[i]),voc.get(V[i]))
