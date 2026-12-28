# matching pursuit of single codes 100/101 (and 11xxx) at every bit position
from dc import *
k=sys.argv[1];a0,a1=int(sys.argv[2]),int(sys.argv[3]);nit=int(sys.argv[4])
x=clip(k);E=LAY[k][0];V=TAB[k]-TAB[k][0];y=(x-TAB[k][0])[:E+30];q=np.load('ref_%s1.npz'%k);h=q['h'];K=16;h=h/h.sum()*1.0 if 0 else h
bits=np.zeros((E+30)*8,'u1')
def rend(b):return np.convolve(V[np.packbits(b)],h,'same')
r=y-rend(bits)
used=[]
for it in range(nit):
    best=[]
    for p in range(a0*8,a1*8):
        if bits[max(0,p-3):p+3].any():continue
        for c in((1,0,0),(1,0,1)):
            i=p>>3;by=np.packbits(np.concatenate([bits[i*8:i*8+16]]).copy());nb=bits[i*8:i*8+16].copy();nb[p-i*8:p-i*8+3]=c;nw=np.packbits(nb);dv=V[nw]-V[by]
            d=dv[0]*np.pad(h,(0,1))+dv[1]*np.pad(h,(1,0));s=r[i-K:i+K+2];g=(s**2).sum()-((s-d)**2).sum();best.append((g,p,c,by,d,i))
    best.sort(key=lambda t:-t[0]);g,p,c,by,d,i=best[0]
    bits[p:p+3]=c;r[i-K:i+K+2]-=d
    alt=[(b[1]-p,''.join(map(str,b[2])),round(b[0]/g,2)) for b in best[1:4] if abs(b[1]-p)<12]
    used.append((p,''.join(map(str,c)),round(float(np.sqrt(g)),2),alt))
used.sort();pp=None
for u in used:print(u[0]//8,u[0]%8,u[1],'gain',u[2],'+%d'%(u[0]-pp) if pp else '',u[3]);pp=u[0]
