# Recover bytes through the codec's low-pass: ICM over byte values with FIR model, MSB-first field view.
# usage: deconv.py noise.pkl prefix enc nbytes out.npy ; prints fit residual and dump-ready bytes
import sys,numpy as np
exec(open(__file__.replace('deconv','dump')).read().split("if __name__")[0])
pkl,k,enc,n,out=sys.argv[1:6];n=int(n);T=ENC[enc]
x=get(pkl,k)[1600:1600+n+8,0].astype('f8');x=np.pad(x,(0,max(0,n+8-len(x))))
base=T[0]
b=tobytes(x[:n],enc)
def fir(y,x,L=12):
    Y=np.stack([np.pad(y,(L,L))[L+j:L+j+len(y)] for j in range(-L,L+1)],1)
    h=np.linalg.lstsq(Y.T@Y+1e-3*np.eye(2*L+1),Y.T@x,rcond=None)[0];return h,Y@h
L=12
for it in range(8):
    y=T[b]
    h,f=fir(y-0,x[:n]);h=(h+h[::-1])/2
    r=x[:n]-np.convolve(y,h[::-1],'same')
    print('iter',it,'rms resid',r[50:-50].std().round(4),'h',h[L-4:L+5].round(3))
    G=(h*h).sum();cost=0
    lam=np.zeros(256);lam[0]=-.0006;lam[[0x24,0x49,0x92]]=-.0006   # weak prior only
    for sweep in range(3):
        ch=0
        for i in range(n):
            lo=max(0,i-L);hi=min(n,i+L+1)
            hh=h[lo-i+L:hi-i+L]
            c=(r[lo:hi]*hh).sum();g=(hh*hh).sum()
            d=T-T[b[i]]
            e=g*d*d-2*d*c+lam*(1+0*d)
            j=int(np.argmin(e))
            if j!=b[i]:
                r[lo:hi]-=d[j]*hh;b[i]=j;ch+=1
        if ch<n*.002:break
print('final resid',r[50:-50].std().round(4))
np.save(out,b)
