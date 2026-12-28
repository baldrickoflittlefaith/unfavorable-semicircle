# does "any file decoded as GSM 6.10" look like the three 160-period clips? usage: gsmstats.py noise.pkl workdir file...
import sys,subprocess,numpy as np
exec(open(__file__.replace('gsmstats','dump')).read().split("if __name__")[0])
def st(n,x):
    o=[]
    for lag in(159,160,161,320):
        m=(len(x)-lag)//160;A=x[:m*160].reshape(-1,160);B=x[lag:lag+m*160].reshape(-1,160)
        a=A-A.mean(1,keepdims=True);b=B-B.mean(1,keepdims=True);sd=A.std(1)*B.std(1);ok=sd>1e-3
        c=(a*b).mean(1)[ok]/sd[ok];o.append((lag,round(float((c>.95).mean()),3)))
    p=np.abs(np.fft.rfft(x[:len(x)//160*160].reshape(-1,160),axis=1)).mean(0)
    print('%-28s n=%d  share of frames r>.95 at lag:'%(n,len(x)),o,' |x|>.98: %.3f'%(np.abs(x)>.98).mean(),' rms',x.std().round(2))
for k in('f47ccf3f','5e1085c4','6c5ca3fd','a77b5c54','58d1586a','8f9439bb'):
    x=get(sys.argv[1],k)[1600:,0];x=x[:np.nonzero(abs(x)>.02)[0][-1]];st('clip '+k,x)
for f in sys.argv[3:]:
    b=open(f,'rb').read(150000);open(sys.argv[2]+'/t.gsm','wb').write(b)
    r=subprocess.run(['ffmpeg','-v','error','-f','gsm','-i',sys.argv[2]+'/t.gsm','-f','s16le','-'],capture_output=True);st('GSM('+f.split('/')[-1][:20]+')',np.frombuffer(r.stdout,'<i2')/32768)
