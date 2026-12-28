"""1a: what stays and what moves. python3 -B motion.py FORM2.npy TMP     (needs TMP/cd.npz from look.py)"""
import sys; from common import *; T=sys.argv[2]; np.set_printoptions(precision=2,suppress=True,linewidth=220); Z=np.load(T+"/cd.npz"); rng=np.random.default_rng(1)
def pc(Q): M=Q.mean(0); m=M.reshape(-1,16)-M.mean((0,1)); v=np.linalg.svd(m,full_matrices=False)[2][0]; P=(Q-M.mean((0,1)))@v; return P if P.mean(0)[:P.shape[1]//3].mean()>P.mean(0)[P.shape[1]//2:].mean() else -P
def shift(a,b,m=12):
    z=lambda v:(v-v.mean())/v.std(); c=np.fft.ifft2(np.fft.fft2(z(a)).conj()*np.fft.fft2(z(b))).real/a.size; o={(dy,dx):c[dy%a.shape[0],dx%a.shape[1]] for dy in range(-m,m+1) for dx in range(-m,m+1)}; k=max(o,key=o.get); return k,o[k],o[(0,0)]
for n,Q in (("C",Z["C"]),("D",Z["D"])):
    P=pc(Q); G=np.array([P[i:i+5].mean(0) for i in range(0,len(P)-4,5)]); k=len(G); R=np.corrcoef(G.reshape(k,-1)); print("\n%s: %d groups of 5; likeness of groups"%(n,k)); print(R)
    print(" neighbours %.3f, first to last %.3f, first to middle %.3f | upside down %.3f, slid 8 rows %.3f"%(np.diag(R,1).mean(),R[0,-1],R[0,k//2],r(G[0],G[1][::-1]),r(G[0],np.roll(G[1],8,0))))
    print(" by distance",np.array([np.diag(R,d).mean() for d in range(1,k)]))
    print(" best shift from group 1 (down, right; r there; r at 0):",[(s[0],round(s[1],2),round(s[2],2)) for s in (shift(G[0],G[i]) for i in range(1,k))])
    h=P.shape[1]
    for nm,sl in (("upper half",slice(0,h//2)),("lower half",slice(h//2,h))): print("  ",nm,[(s[0],round(s[1],2),round(s[2],2)) for s in (shift(G[0][sl],G[i][sl]) for i in range(1,k))])
    S=np.corrcoef(P.reshape(len(P),-1)); print(" single pictures by distance 1..", np.array([np.diag(S,d).mean() for d in (1,2,3,4,5,8,12,16,20,25,30,35,40,45)]), "last to first %.3f"%S[-1,0], "neighbour spread", np.percentile(np.diag(S,1),(0,10,50,90,100)))
    print(" neighbour likeness, picture by picture", np.diag(S,1))
    f=P.mean((1,2)); od=P[:,1::2].mean((1,2)); ev=P[:,::2].mean((1,2)); print(" whole-picture level / sd of blocks:",(f-f.mean())/P.mean(0).std()); print(" change from picture to picture %.4f, odd against even rows %.4f"%(np.diff(f).std(),np.diff(od-ev).std()/2),"r odd/even",r(np.diff(od),np.diff(ev)))
    m=lambda A: A.std(0,ddof=1); real=m(G); rnd=np.array([m(np.array([P[p[i:i+5]].mean(0) for i in range(0,k*5,5)])) for p in (rng.permutation(len(P)) for _ in range(200))]); hi=np.percentile(rnd,99,0); import scipy.ndimage as nd; from scipy.ndimage import uniform_filter as u
    lab,c=nd.label(real>hi); sz=np.bincount(lab.ravel())[1:]; print(" blocks over the random 99%%: %.3f (luck .01); largest patches"%(real>hi).mean(),sorted(sz)[-5:]); print(" share over, by rows of 1/8:",np.array([(real>hi)[i*h//8:(i+1)*h//8].mean() for i in range(8)]),"by columns:",np.array([(real>hi)[:,i*h//4:(i+1)*h//4].mean() for i in range(8)]))
    z=6 if n=="C" else 9; lo,hi2=np.percentile(G,(2,98)); t=lambda a:np.kron(np.clip((a-lo)/(hi2-lo)*255,0,255),np.ones((z,z))).astype(np.uint8)
    sheet([("pictures %d-%d"%(i*5+1,i*5+5),t(a)) for i,a in enumerate(G)],3,T+"/groups_%s.png"%n); sheet([("how much a block changes",g(real,(z,z))),("over the random level",((real>hi)*255).astype(np.uint8).repeat(z,0).repeat(z,1))],2,T+"/change_%s.png"%n)
B=Z["B"]; m=B.mean(3); w=B-np.median(B.reshape(-1,8),0); 
busy=np.abs(m).mean(2)      # rows
print("\nB: busy rows, first and last, per picture"); 
out=[]
for i in range(46): q=busy[i]>.5*np.median(np.sort(busy[i])[-20:]); j=np.flatnonzero(np.convolve(q,np.ones(5),"same")>=3); out.append((int(j[0]),int(j[-1])))
print(out)
