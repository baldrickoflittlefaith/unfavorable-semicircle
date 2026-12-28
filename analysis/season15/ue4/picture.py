# caf5ccfe + d7eb3980 combined picture of the shared 3-bit area, and 06c77a84's: pic.py noise.pkl out.png
import sys,numpy as np,pickle
from PIL import Image
d=pickle.load(open(sys.argv[1],'rb'));g=lambda k:[v for m,v in d.items() if m.startswith(k)][0]['a'][1600:,0].astype('f8')*128
def on(x,s,rows):
    """per byte: 0 = zero byte, 1 = byte of the 92 49 24 run; levels learnt per column phase"""
    v=x[s:s+rows*48].reshape(rows,48);z=np.zeros_like(v)
    for p in range(3):
        q=v[:,p::3];lo,hi=np.percentile(q,[8,92]) ;m=q.ravel()
        c=np.array([lo,hi])
        for _ in range(30):
            k=abs(m[:,None]-c).argmin(1);c=np.array([np.median(m[k==j]) if (k==j).any() else c[j] for j in(0,1)])
        base=-127 if x is a else -21.4
        if abs(c[1]-base)<abs(c[0]-base):c=c[::-1]
        z[:,p::3]=(q-c[0])/(c[1]-c[0]);print('phase',p,'levels',c.round(1))
    return np.clip(z,-.3,1.3)
a,b,c=g('caf5ccfe'),g('d7eb3980'),g('06c77a84')
R=128;s=6144-20+0
A=on(a,s,127);B=on(b,s+26,127);print('agreement',np.corrcoef(A.ravel(),B.ravel())[0,1])
J=(A+B)/2
r=26  # put the vertical seam at the left edge
def seam(M):
    # roll by bytes in reading order
    f=M.ravel()
    e=[abs(np.diff(np.roll(M,-k,1)[:, [47,0]],axis=1)).mean() for k in range(48)]
    return e
C=on(c,s,130)
im=[np.roll(J,0,1),C]
def up(M,roll):
    f=np.concatenate([np.zeros(48)+0,M.ravel(),np.zeros(48)]);f=f[48+roll:];n=len(f)//48;M=f[:n*48].reshape(n,48)[:127]
    return np.asarray(Image.fromarray((np.clip(M,0,1)*255).astype('u1')).resize((48*12,127*4),Image.BILINEAR))
rl=int(sys.argv[3]) if len(sys.argv)>3 else 18
P=[up(A,rl),up(B,rl),up(J,rl),up(C,int(sys.argv[4]))]
W=np.full((127*4,4*576+60),90,'u1')
for i,p in enumerate(P):W[:,i*596:i*596+576]=p
Image.fromarray(W).save(sys.argv[2])
