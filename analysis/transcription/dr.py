import numpy as np,sys
S=sys.argv[1]; src=open(S+"/lk.py").read().split('lock=load')[0]; exec(src)
L=np.load(S+"/lock_L.npy");R=np.load(S+"/lock_R.npy")
def im(y,rate,a,b,w,z=1,off=0):
    s=y[int(a*rate)+off:int(b*rate)]; h=len(s)//w; return np.kron(norm(s[:h*w].reshape(h,w)),np.ones((z,z)))
def row(ims,p):
    H=max(i.shape[0] for i in ims); png(np.hstack([np.pad(i,((0,H-i.shape[0]),(0,8)),constant_values=60) for i in ims]),p)
row([im(L,375,40,340,256,2),im(L,375,195,345,192,2)],S+"/d1.png")
row([im(L,375,375,450,146,3),im(L,375,455,520,156,3)],S+"/d2.png")
row([im(R,480,875,1000,1536,1)],S+"/d3.png")
# pentagrams: fine wrap near 4:30, left & right, widths from the wiki at x100
lk=load(glob.glob(P+"/one-offs/first-channel/*LOCK-P5*")[0],255,45)
row([np.kron(norm(dec(lk[:,c],100)[m][:63*2*160].reshape(-1,126)),np.ones((3,3))) for c in (0,1) for m in (0,1)],S+"/d4.png")
