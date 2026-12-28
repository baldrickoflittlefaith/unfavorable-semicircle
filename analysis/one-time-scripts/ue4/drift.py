import sys,pickle,numpy as np;sys.path.insert(0,'/tmp/work/ue4')
import clips as C
k=sys.argv[1];enc,ch=C.CL[k];O=pickle.load(open('dec_%s.pkl'%k,'rb'));S=C.load()[k]
end=O[-1][0]+O[-1][1]+5;b=np.zeros(end,'u1')
for p,L,w in O:
    b[p]=L+1
    if w:b[p+4:p+4+L]=list(w[0].encode())
    else:b[p+4:p+4+L]=105
x=C.TAB[enc][b];n=end//ch*ch;W=300
f=np.fft.rfftfreq(W//ch)
for i in range(0,n-W,150):
  out=[]
  best=[]
  for c in range(ch):
    X=x[i+c:i+W:ch];Y=S[i+c:i+W:ch];h=np.hanning(len(X));X=(X-X.mean())*h;Y=(Y-Y.mean())*h
    FX=np.fft.rfft(X);FY=np.fft.rfft(Y);g=np.fft.rfftfreq(len(X));m=(g>.02)&(g<.32)
    ds=np.arange(-3,3,.02);q=[(FY[m]*np.conj(FX[m])*np.exp(2j*np.pi*g[m]*d)).real.sum() for d in ds];j=int(np.argmax(q))
    best.append((round(ds[j],2),round(q[j]/np.sqrt((abs(FX[m])**2).sum()*(abs(FY[m])**2).sum()),3)))
  print(i,best)
