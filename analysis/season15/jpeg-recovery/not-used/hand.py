# score a level map directly: bytes of the DC scan from the map, against the sound
from dc import *
def bytes_of(L,E,pad):
    U=(L-(L&1))//2;d=np.diff(U.reshape(-1),prepend=U.reshape(-1)[0]);v=np.zeros(L.size*3,int);v[::3]=d
    s=''.join(code(int(a)) for a in v)+'1'*pad;s=s.rjust(E*8,'0')[-E*8:];return np.packbits(np.frombuffer(s.encode(),'u1')-48)
def resid(k,L,pad,h):
    E=LAY[k][0];V=TAB[k];V=V-V[0];y=clip(k)[:E]-TAB[k][0];return y-np.convolve(V[bytes_of(L,E,pad)],h,'same'),y
if __name__=='__main__':
    k='caf5ccfe';q=np.load('ref_%s1.npz'%k);r=q['P'][:,:,0].astype(int);h=q['h'];r[127,84:]=r[126,84:]
    # label connected regions
    lab=-np.ones((128,128),int);n=0;sz=[]
    for i in range(128):
        for j in range(128):
            if lab[i,j]<0:
                st=[(i,j)];lab[i,j]=n;c=0
                while st:
                    a,b=st.pop();c+=1
                    for u,w in((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                        if 0<=u<128 and 0<=w<128 and lab[u,w]<0 and r[u,w]==r[a,b]:lab[u,w]=n;st.append((u,w))
                sz.append((c,n,int(r[i,j]),(i,j)));n+=1
    print(sorted(sz,reverse=True)[:12])
    # neighbours' walk: every region's level relative to big black K
    big=[s[1] for s in sorted(sz,reverse=True) if s[0]>=20]
    import itertools
    K=lab[80,60];b1=lab[120,35];b2=lab[120,80];W0=lab[30,60]
    for e1 in(-1,1):
        for e2 in(-1,1):
            for w in(-1,1):
                L=r.copy();L[lab==b1]=e1;L[lab==b2]=e2;L[lab==W0]=w
                R=[]
                for pad in range(8):
                    res,y=resid(k,L,pad,h);R.append((round(float((res[4880:5970]**2).sum()),2),pad))
                print('blob1 %+d blob2 %+d white %+d'%(e1,e2,w),'residual energy',sorted(R)[:3],'nothing predicted: %.2f'%(y[4880:5970]**2).sum())
