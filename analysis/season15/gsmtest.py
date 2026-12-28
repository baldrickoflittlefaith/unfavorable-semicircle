# decode files-as-GSM-6.10 (all-zero, all-FF, repeated 4/8/16-byte patterns) and compare the settled 160-sample frame with the clips' repeated frames
# usage: gsmtest.py noise.pkl workdir
import sys,subprocess,numpy as np
exec(open(__file__.replace('gsmtest','dump')).read().split("if __name__")[0])
W=sys.argv[2]
def dec(b,codec='gsm'):
    f=W+'/t.gsm';open(f,'wb').write(b)
    r=subprocess.run(['ffmpeg','-v','error','-f','gsm','-ar','8000','-i',f,'-f','s16le','-'],capture_output=True);return np.frombuffer(r.stdout,'<i2')/32768
fr={}
for name,b in(('zeros',b'\0'*33*60),('ff',b'\xff'*33*60)):
    y=dec(b);fr[name]=y[-160:]if len(y) else None;print(name,'decoded',len(y),'last-frame range',y[-160:].min().round(3),y[-160:].max().round(3),'repeat err',np.abs(y[-160:]-y[-320:-160]).max().round(4))
rng=np.random.default_rng(0);nul=dec(rng.integers(0,256,33*60,dtype='u1').tobytes())
for k in('f47ccf3f','5e1085c4','6c5ca3fd'):
    x=get(sys.argv[1],k)[:,0];n=len(x)//160-3;off=0
    best={}
    for name,t in fr.items():
        t0=t-t.mean();o=[]
        X=np.lib.stride_tricks.sliding_window_view(x[2000:],160)[::1]
        m=X.mean(1);sd=X.std(1);c=(X@t0)/160/(sd*t0.std()+1e-9);c[sd<.01]=0
        hit=np.nonzero(c>.97)[0];print(k,name,'max r %.4f'%c.max(),'windows r>.97:',len(hit),'phase mod 160 of hits:',np.bincount(hit%160,minlength=160).argmax() if len(hit) else None,'share at top phase +-1: %.2f'%(max(np.bincount(hit%160,minlength=160))/len(hit)*1 if len(hit) else 0))
    t=nul[-160:];t0=t-t.mean();c=(X@t0)/160/(sd*t0.std()+1e-9);print('   control random frame max r %.3f'%c.max())
