# section map: per window best autocorrelation lags, mean/std. usage: periods.py noise.pkl prefix win [maxlen]
import sys,numpy as np
exec(open(__file__.replace('periods','dump')).read().split("if __name__")[0])
a=get(sys.argv[1],sys.argv[2])[1600:].astype('f8');W=int(sys.argv[3])
s=a[:,0] if a.shape[1]==1 or abs(a[:,0]-a[:,1]).max()<1e-4 else a.reshape(-1)
s=s[:np.nonzero(abs(s)>.02)[0][-1]+1]
if len(sys.argv)>4:s=s[:int(sys.argv[4])]
print(sys.argv[2],'len',len(s))
for i in range(0,len(s)-W//2,W):
    v=s[i:i+W];m,sd=v.mean(),v.std();v=(v-m)
    F=np.fft.rfft(v,4*W);ac=np.fft.irfft(abs(F)**2)[:W//2];ac=ac/ac[0]*W/(W-np.arange(W//2))
    L=[j for j in range(5,min(400,W//2-1)) if ac[j]>ac[j-1] and ac[j]>=ac[j+1] and ac[j]>4.5/np.sqrt(W)]
    L.sort(key=lambda j:-ac[j]);print('%7d m%+.2f sd%.2f'%(i,m,sd),' '.join('%d:%.2f'%(j,ac[j]) for j in L[:9]))
