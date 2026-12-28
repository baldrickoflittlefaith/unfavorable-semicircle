# read the 68-byte export table of a Blueprint clip and look for the generated class and its parent.
# usage: exports.py noise.pkl clip first_byte records [number of imports]
import sys,os,numpy as np
A=os.path.dirname(os.path.abspath(__file__))+'/';pkl,k,org,n=sys.argv[1:5];nimp=int(sys.argv[5]) if len(sys.argv)>5 else 200
sys.path.insert(0,A+'../ue4');sys.argv=['x',pkl];import clips as C;S=C.load()[k]*128;enc,ch=C.CL[k];H=np.load(A+'fir/fir_%s.npy'%k);lev=C.TAB[enc]*128;J=(len(H)-1)//2
VAR=(0,1,4,5,8,9,12,20,21,22,24,25,28,29,30,32)     # 1 and 5 stand for the three high bytes of a (negative) index
def fit(o,n,full=False):
    T=68*n;ix={}
    for i in range(n):
        for q in VAR:ix[68*i+q]=len(ix) if 68*i+q not in ix else 0
    m=len(ix)
    for i in range(n):
        for a in(1,5):ix[68*i+a+1]=ix[68*i+a+2]=ix[68*i+a]
    G=np.zeros((T,m));y=S[o:o+T]-lev[0]*H.sum()
    for i in range(T):
        for j in range(-J,J+1):
            c=i-j*ch
            if c in ix:G[i,ix[c]]+=H[j+J]
    u,*_=np.linalg.lstsq(G,y,rcond=None);r=y-G@u;s=np.sqrt((r**2).sum()/(T-m))
    return (s,u.reshape(n,len(VAR))+lev[0]) if full else s
if ':' in org:
    a,b=map(int,org.split(':'));f=sorted((float(fit(o,8)),o) for o in range(a,b));print(k,'origins',[(round(x,1),o) for x,o in f[:6]]);sys.exit()
org=int(org);n=int(n);s,u=fit(org,n,True);print(k,'exports from',org,'records',n,'residual %.1f'%s)
near=lambda v:int(np.argmin(abs(lev-v)))
for i in range(n):
    g=dict(zip(VAR,u[i]));sup=near(g[4]);sg=abs(g[5]-lev[0])>abs(g[5]-lev[255])
    if i<int(os.environ.get('SHOW',0)) or sg:print('%4d class -%d%s  super -%d (sign bytes %.0f, 255 would be %.0f, 0 would be %.0f)  outer %d name %d'%(i+1,256-near(g[0]),'',256-sup,g[5],lev[255],lev[0],near(g[8]),near(g[12])))
