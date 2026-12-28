import pickle,numpy as np,sys
import clips as C
O=pickle.load(open('dec_0ab.pkl','rb'));S=(np.load('0ab.npy')-128)/128;end=(O[-1][0]+O[-1][1]+5)//2*2;b=np.zeros(end,'u1');ok=np.zeros(end,bool)
for p,L,w in O:
    b[p]=L+1
    if w and w[2]<float(sys.argv[1]):b[p+4:p+4+L]=list(w[0].encode());ok[p:p+5+L]=1
x=C.TAB['u8'][b[:end]];x=x[:end];n=end;G=24
A=np.array([np.pad(x,(G,G))[G-j*2:G-j*2+n] for j in range(-12,13)]).T;v=np.array([np.pad(ok[:n],(G,G))[G-j*2:G-j*2+n] for j in range(-4,5)]).all(0)
h0=np.load('fir_id.npy');y=S[:n]
for _ in range(3):
    h=np.linalg.lstsq(np.r_[A[v],np.eye(25)],np.r_[y[v],h0],rcond=None)[0];r=y-A@h;sd=1.48*np.median(abs(r[v]));print(v.sum(),'sd %.2f'%(sd*128));v&=abs(r)<4*sd
print(h.round(2));np.save('fir_0ab.npy',h)
