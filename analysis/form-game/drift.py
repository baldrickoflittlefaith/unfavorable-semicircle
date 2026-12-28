"""What is left when the mean picture is taken away: does it drift, and does the end join the beginning? python3 -B drift.py FORM2.npy TMP"""
import sys; from common import *; T=sys.argv[2]; np.set_printoptions(precision=3,suppress=True,linewidth=220); Z=np.load(T+"/cd.npz"); rng=np.random.default_rng(2)
F2=np.fft.fft2
for n,Q in (("C",Z["C"]),("D",Z["D"])):
    Q=Q-Q.mean(0); Q=Q/Q.std((0,1,2)); k,h,w,_=Q.shape; f=h//64 if h>=64 else 1; s=h/64
    X=np.einsum('iyxs,jyxs->ij',Q,Q)/(h*w*16); d=np.sqrt(np.diag(X)); X=X/np.outer(d,d)
    print("\n%s: rest of pictures n apart, n=1..8 inside: "%n,np.array([np.diag(X,i).mean() for i in range(1,9)]),"far apart (15-25)",np.mean([np.diag(X,i).mean() for i in range(15,26)]))
    print("   across the join (n=1..8):",np.array([np.mean([X[k-i+j,j] for j in range(i)]) for i in range(1,9)]),"single pairs inside n=1: lowest %.3f"%np.diag(X,1).min(), " leaving out the last picture:",np.array([np.mean([X[k-1-i+j,j] for j in range(i)]) for i in range(1,5)]))
    p=[(lambda q:X[q][:,q])(rng.permutation(k)) for _ in range(300)]; print("   random order, across the join n=1: 99%% %.3f"%np.percentile([a[-1,0] for a in p],99))
    # local likeness map: neighbours, by row and column
    c=(Q[1:]*Q[:-1]).mean((0,3)); print("   likeness of neighbours by eighths of the rows",np.array([c[i*h//8:(i+1)*h//8].mean() for i in range(8)]),"columns",np.array([c[:,i*w//8:(i+1)*w//8].mean() for i in range(8)]))
    sheet([("likeness of one picture to the next, mean taken away",g(np.array(c),(6*64//h,)*2))],1,T+"/like_%s.png"%n)
    for b in range(8):
        sl=slice(b*h//8,(b+1)*h//8); q=Q[:,sl]; FQ=F2(q,axes=(1,2)); o=[]
        for lag in range(1,7):
            r2=np.fft.ifft2((FQ[:-lag].conj()*FQ[lag:]).mean((0,3))).real/(h//8*w); hh=h//8; m=6; V=np.array([[r2[dy%hh,dx%w] for dx in range(-m,m+1)] for dy in range(-min(m,hh//2-1),min(m,hh//2-1)+1)]); i=np.unravel_index(V.argmax(),V.shape); o.append((int(i[0]-V.shape[0]//2),int(i[1]-m),round(float(V.max()),3)))
        print("   rows %d-%d: best slide (down, right, likeness) for pictures 1..6 apart"%(sl.start,sl.stop-1),o)
