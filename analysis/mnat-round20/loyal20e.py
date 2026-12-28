"""loyal20e.py REPO WORK TUNES : are LOYAL's two steps a value the left and the right side, one after the other? Marks 4d in CHECKS.txt"""
import sys,numpy as np
exec(open(__file__.replace('20e','20b')).read().split("print('sides of LOYAL")[0])
ST=7285.675; pv=dec(P+'/sources/reference-files/itunes/fairy-tail-theme-preview.m4a')      # 44,100 a second
def steps(x,ph):
    n=int((len(x)/R-1)*ST); c=np.r_[0,np.cumsum(x)]; e=(np.arange(n+1)+ph)/ST*R; f=np.interp(e,np.arange(len(c)),c); return np.diff(f)/(R/ST)
def phase(x):
    """the phase at which the value changes most between the steps and least inside them"""
    o=[]; k=np.arange(int((len(x)/R-1)*ST))
    d=np.abs(np.diff(x))
    for ph in np.arange(0,1,.05): e=(k+ph)/ST*R; o.append(np.interp(e-.5,np.arange(len(d)),d).mean())
    return np.arange(0,1,.05)[int(np.argmax(o))],max(o)/np.mean(o)
def judge(name,x):
    ph,sh=phase(x); s=steps(x,ph); E=s[0::2]; O=s[1::2]; m=min(len(E),len(O)); mid=pv.sum(1); k,_=lag(E[:m]+O[:m],mid)
    print('%-30s phase %.2f, sharpness %.2f'%(name,ph,sh)); out={}
    for nm,Z in(('even',E),('odd',O)):
        best=None
        for d in range(-3,4):
            a=max(0,-(k+d)); n=min(len(pv)-a,len(Z)-(k+d)-a); z=Z[k+d+a:k+d+a+n]; M=np.corrcoef(np.stack([z,pv[a:a+n,0],pv[a:a+n,1]])); zl,zr,lr=M[0,1],M[0,2],M[1,2]
            pl=(zl-zr*lr)/np.sqrt((1-zr**2)*(1-lr**2)); pr=(zr-zl*lr)/np.sqrt((1-zl**2)*(1-lr**2)); t=max(abs(pl),abs(pr))
            if best is None or t>best[0]: best=(t,d,zl,zr,pl,pr)
        print('   %-5s shift %+d | likeness left %+.3f right %+.3f | alone: left %+.3f right %+.3f'%((nm,)+best[1:]),flush=True)
    return s,k
s,k=judge('LOYAL',L[:,0]); np.save(W+'/steps.npy',s)
E=s[0::2]; O=s[1::2]; m=min(len(E),len(O)); print('   values of the steps, share over 0.6 of the highest: %.3f'%(np.abs(s)>.6*np.abs(s).max()).mean(),'| even and odd alike %.3f'%np.corrcoef(E[:m],O[:m])[0,1],'| odd and the next even %.3f'%np.corrcoef(O[:m-1],E[1:m])[0,1])
def plant(row):
    h=np.clip(row/row.std()*30,-1,1)*.95; t=np.arange(int(len(h)/ST*R))/R*ST; z=-h[np.minimum(t.astype(int),len(h)-1)]; wavfile.write(W+'/pe.wav',R,np.stack([z,z],1).astype('f4')); ff(['-i',W+'/pe.wav','-c:a','libvorbis','-b:a','128k',W+'/pe.ogg']); return dec(W+'/pe.ogg')[:,0]
n=20*44100; judge('plant: sides in turn',plant(pv[:n].reshape(-1))); judge('plant: each value twice',plant(np.repeat(pv[:n].mean(1),2)))
