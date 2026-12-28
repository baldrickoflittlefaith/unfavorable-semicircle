"""gen20b.py WORK : returns of the course and scale of the held pieces, with luck and plants (marks 1 in CHECKS.txt)"""
import sys,numpy as np; from course import B,H,R
rng=np.random.default_rng(21); C=np.load(sys.argv[1]+'/course.npy'); dt=H/R
def unwrap(c): return 12*np.unwrap(c/B*2*np.pi)/2/np.pi
def pieces(c,m=2):
    """held pieces: neighbours within 2/240 octave. start, length, middle (half tones, folded)"""
    j=np.r_[0,np.flatnonzero(np.abs((np.diff(c)+B/2)%B-B/2)>m)+1,len(c)]; return [(a,b-a,np.median(c[a:b])*12/B) for a,b in zip(j[:-1],j[1:])]
# phase form: a piece is e^{i pitch}, so slips of an octave do not count
def best(z,mode,L,step,gap):
    z=z.astype(np.complex64); T=np.lib.stride_tricks.sliding_window_view(z,L)[::step]; lim=np.exp(-.5*(2*np.pi/12)**2)
    ok=np.abs(T.mean(1))<lim; I=np.flatnonzero(ok); T=T[I].T.copy(); g=(0,0,0)
    for u in range(0,len(I),500):                     # own tuning free
        a=T[:,u:u+500].T; a={'plain':a,'over':np.conj(a),'back':a[:,::-1]}[mode]; G=np.abs(a.conj()@T)/L
        G[np.abs(I[u:u+500,None]-I[None])*step<gap]=0; k=np.unravel_index(G.argmax(),G.shape)
        if G[k]>g[0]: g=(float(G[k]),int(I[u+k[0]])*step,int(I[k[1]])*step)
    return g
D=4; c=C[0]; end=int(2190/dt); c=c[:end]; z=np.exp(2j*np.pi*c/B)[::D]; L=int(20/dt/D); st=1; gap=L
real={m:best(z,m,L,st,gap) for m in('plain','over','back')}
P=pieces(c); d=np.array([p[1] for p in P]); v=np.array([p[2] for p in P]); s=(np.diff(v)+6)%12-6
luck={m:[] for m in real}
for i in range(60):
    o=rng.permutation(len(d)); w=np.r_[v[0],v[0]+np.cumsum(rng.permutation(s))]; q=np.repeat(w,d[o])[:len(c)]; zz=np.exp(2j*np.pi*q/12)[::D]
    for m in luck: luck[m].append(best(zz,m,L,st,gap)[0])
for m in real: print('return',m,'best likeness %.3f at %.0f and %.0f s'%(real[m][0],real[m][1]*D*dt,real[m][2]*D*dt),'| luck middle %.3f, 99%% %.3f, highest %.3f'%(np.median(luck[m]),np.quantile(luck[m],.99),max(luck[m])),'| OVER' if real[m][0]>np.quantile(luck[m],.99) else '| not over')
for m in real:
    n=0;T=np.quantile(luck[m],.99)
    for i in range(40):
        o=rng.permutation(len(d)); w=np.r_[v[0],v[0]+np.cumsum(rng.permutation(s))]; y=np.repeat(w,d[o])[:len(c)]*B/12; n20=int(20/dt)
        while 1:
            a,b=rng.integers(0,len(c)-n20,2)
            if abs(a-b)>2*n20 and np.abs(np.exp(2j*np.pi*y[a:a+n20]/B).mean())<.87: break
        p=y[a:a+n20].copy(); p={'plain':p,'over':-p,'back':p[::-1]}[m]; y[b:b+n20]=p+rng.normal(0,.3*20,n20)+rng.uniform(0,B)
        g,i1,j1=best(np.exp(2j*np.pi*y/B)[::D],m,L,st,gap); o=sorted((i1*D,j1*D)); w=sorted((a,b)); n+=g>T and max(abs(o[0]-w[0]),abs(o[1]-w[1]))*dt<2
    print('planted returns',m,n,'of 40')
# scale
h=[p for p in P if p[1]*dt>=.3]; V=np.array([p[2] for p in h]); print('held pieces of 0.3 s or more',len(V),'of',len(P),'| together',round(sum(p[1] for p in h)*dt),'s')
steps=np.round(12/np.arange(5,25),4)           # even divisions of the octave, 5 to 24
def lad(V): return np.array([np.abs(np.exp(2j*np.pi*V/q).mean()) for q in steps])
rl=lad(V); 
def smooth(V,k=1.25): return V+rng.uniform(-k,k,V.shape)
lk=np.array([lad(smooth(V)).max() for _ in range(1000)]); print('ladder: best',rl.max().round(4),'at',steps[rl.argmax()],'half tones | twelve to the octave',rl[steps==1][0].round(4),'| luck 99%',np.quantile(lk,.99).round(4))
n=0
for i in range(40):
    q=steps[rng.integers(0,len(steps))]; y=np.round(smooth(V)/q)*q+rng.normal(0,.2,len(V)); l=lad(y); n+=(l.max()>np.quantile(lk,.99)) and steps[l.argmax()]==q
print('planted ladders named',n,'of 40')
dv=(np.diff(V)+6)%12-6; g=np.abs(dv); print('steps between held pieces, half tones, 10 to 90%:',np.percentile(g,[10,25,50,75,90]).round(2))
ratio=12*np.log2([3/2,4/3,5/4,6/5,9/8]); hit=np.mean(np.min(np.abs(g[:,None]-np.minimum(ratio,12-ratio)),1)<.2)
lk=[]; 
for _ in range(1000): lk.append(np.mean(np.min(np.abs(np.abs(g+rng.uniform(-1.2,1.2,len(g)))[:,None]-np.minimum(ratio,12-ratio)),1)<.2))
print('steps near a simple ratio (3:2, 4:3, 5:4, 6:5, 9:8; 0.2 half tones): %.3f | luck middle %.3f, 99%% %.3f'%(hit,np.median(lk),np.quantile(lk,.99)))
