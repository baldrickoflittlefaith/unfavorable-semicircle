"""build.py WORK NAME... : put the pieces back along the path, and check it. -> WORK/NAME.npy (sides x samples, float), printed checks"""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../stretching'); sys.dont_write_bytecode=True
import numpy as np; from marks import cutmark
W=sys.argv[1]; S,OV=5160,352; n=S-OV; SR=44100
def put(x,p,pos,ks):
    """average of all pieces ks at their places; returns the sound and how many pieces cover each sample"""
    o=np.zeros(pos.max()+S); w=np.zeros_like(o); h=np.minimum(1,np.minimum(np.arange(1,n+1),np.arange(n,0,-1))/200)
    for k in ks: b=x[k*S+p+OV:(k+1)*S+p]; o[pos[k]:pos[k]+n]+=b*h; w[pos[k]:pos[k]+n]+=h
    return o/np.maximum(w,1e-3),w
def lay(r,p,pos,L):
    """the restored sound stretched again along the path: whole pieces with 352-sample straight fades"""
    y=np.zeros(L); f=np.arange(OV)/OV
    for k in range(len(pos)):
        a=k*S+p; e=r[max(pos[k]-OV,0):pos[k]+n]; e=np.pad(e,(OV+n-len(e),0)) if pos[k]<OV else e; m=min(len(e),L-a); g=np.ones(len(e)); g[:OV]=f; y[a:a+m]+=(e*g)[:m]
        t=r[pos[k]+n:pos[k]+n+OV]; t=np.pad(t,(0,OV-len(t))); b=a+S; m=min(OV,L-b)
        if m>0: y[b:b+m]+=(t*(1-f))[:m]
    return y
def blocks(a,b): m=len(a)//SR; a,b=a[:m*SR].reshape(m,SR),b[:m*SR].reshape(m,SR); return (a*b).sum(1)/np.sqrt((a*a).sum(1)*(b*b).sum(1)+1e-9)
def put_pieces(x,p,pos,odd):
    """hold-out: sound from every other piece only, against the pieces left out"""
    r,w=put(x,p,pos,range(odd,len(pos),2)); c=[]
    for k in range(1-odd,len(pos),2):
        if k<2 or k>len(pos)-3: continue
        q=slice(pos[k],pos[k]+n); g=w[q]>.5; a=x[k*S+p+OV:(k+1)*S+p][g]; b=r[q][g]
        if g.sum()>1000: c.append((a@b)/np.sqrt((a@a)*(b@b)+1e-9))
    return np.array(c)
if __name__=='__main__':
    for name in sys.argv[2:]:
        z=np.load(f'{W}/path_{name}.npz'); p=int(z['p']); pos=z['pos']-z['pos'].min(); out=[]
        for q in (('neo-left','neo-right') if name=='neo' else (name,)):
            x=np.load(f'{W}/raw_{q}.npz')['x'].astype(float); r,w=put(x,p,pos,range(len(pos))); out.append(r); a,b=p+S,p+S*(len(pos)-1); c=blocks(lay(r,p,pos,len(x))[a:b],x[a:b]); h=np.r_[put_pieces(x,p,pos,0),put_pieces(x,p,pos,1)]
            print(q,'restored %.2f s, slowed %.3f times'%(len(r)/SR,S/float(z['D'])),'| stretched again, 1 s blocks: middle %.4f, .8 or more %.4f, lowest %.3f'%(np.median(c),(c>=.8).mean(),c.min()),'| pieces left out: middle %.4f, .8 or more %.4f'%(np.median(h),(h>=.8).mean()),flush=True)
            for lab,sig in (('video',x[a:b]),('restored',r)):
                T=min(60*SR,len(sig)); C=[cutmark(sig[t:t+T]) for t in np.linspace(0,len(sig)-T,1 if T==len(sig) else 4).astype(int)]; print('   join line',lab,' '.join('%.0f:%.1f'%(c['step'],c['z']) for c in C),flush=True)
        np.save(f'{W}/{name}.npy',np.array(out,'f4'))
