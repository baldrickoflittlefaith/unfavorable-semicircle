import pickle,numpy as np
L=pickle.load(open('letters.pkl','rb'));d=pickle.load(open('noise.pkl','rb'))
sr=44100
def bp(x,hop=11):
    n=len(x);N=1<<int(np.ceil(np.log2(n)));F=np.fft.rfft(x,N);f=np.fft.rfftfreq(N,1/sr);F[(f<90)|(f>1700)]=0
    return np.fft.irfft(F,N)[:n][::hop]
T={}
for m,(v,a) in L.items():
    if v[0] in T or v[1] in('15','20','26'):continue
    e=np.nonzero(np.abs(a)>.02)[0];y=bp(a[e[0]:e[-1]+1]);T[v[0]]=y
def nc(x,t):
    n=len(t)
    if len(x)<n:return -1,0
    N=1<<int(np.ceil(np.log2(len(x)+n)));c=np.fft.irfft(np.fft.rfft(x,N)*np.conj(np.fft.rfft(t,N)),N)[:len(x)-n+1]
    s=np.concatenate([[0],np.cumsum(x.astype('f8')**2)]);v=s[n:]-s[:-n];r=c/np.sqrt((t@t)*np.maximum(v,1e-3));i=int(np.argmax(r));return float(r[i]),i*11/sr
X=[(o['label'],m[:8],o['a'].mean(1),o['seasons'],o['count']) for m,o in d.items() if o['label']!='silence']
X+=[('char '+v[0],m[:8],a,[int(v[1])],0) for m,(v,a) in L.items() if v[1] in('15','20')or(v[1]=='26')]
for lb,m,x,s,c in X:
    y=bp(np.ascontiguousarray(x));r=sorted([(nc(y,t),k) for k,t in T.items()],reverse=True)[:3]
    if r[0][0][0]>.55 or 'char' in lb: print(lb,m,s,c,[(k,round(a,2),round(b,2)) for (a,b),k in r])
