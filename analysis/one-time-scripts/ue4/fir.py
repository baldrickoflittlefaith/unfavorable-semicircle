# fit FIR for a clip from its decoded names: fir.py clip
import sys,pickle,numpy as np;sys.path.insert(0,'/tmp/work/ue4')
import clips as C
k=sys.argv[1];lim=float(sys.argv[2]);enc,ch=C.CL[k];O=pickle.load(open('dec_%s.pkl'%k,'rb'));S=C.load()[k];bps=2 if enc=='s16' else 1
end=O[-1][0]+O[-1][1]+5;end-=end%2;b=np.zeros(end,'u1');ok=np.zeros(end,bool)
for p,L,w in O:
    b[p]=L+1
    if w and w[2]<lim:b[p+4:p+4+L]=list(w[0].encode())
    ok[p:p+4+L+1]=bool(w and w[2]<lim)
if bps==2:x=b.view('<i2')/32768.;ok=ok[::2]&ok[1::2]
else:x=C.TAB[enc][b]
n=len(x);G=12*ch;A=np.array([np.pad(x,(G,G))[G-j*ch:G-j*ch+n] for j in range(-12,13)]).T
v=np.array([np.pad(ok,(G,G))[G-j*ch:G-j*ch+n] for j in range(-7,8)]).all(0)
y=S[:n]
for it in range(4):
    h0=np.load('firbase.npy');h=np.linalg.lstsq(np.r_[A[v],np.eye(25)*1.],np.r_[y[v],h0],rcond=None)[0];r=y-A@h;sd=1.48*np.median(abs(r[v]));v&=abs(r)<4*sd
    print(v.sum(),'robust sd*128 %.2f'%(sd*128),'sum %.3f'%h.sum())
print(h.round(3));np.save('fir_%s.npy'%k,h)
