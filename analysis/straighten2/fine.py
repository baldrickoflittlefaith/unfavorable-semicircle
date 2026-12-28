"""fine.py NET SEASON FROM TO W1 W2 : evidence in single steps of width, three seeds and three starting loss rates each; asked after season-S-widths.txt had been seen"""
from season import *
net=getnet(sys.argv[1]); x,_,_=st.season(sys.argv[2]); a,b=int(sys.argv[3]),int(sys.argv[4]); x=np.ascontiguousarray(x[a:b],np.float32); _,_,Y,V=packed(x); r100=float(alone(net,Y,V,100).sum()); R_={}
for w in range(int(sys.argv[5]),int(sys.argv[6])+1):
    u=float(alone(net,Y,V,w).sum()); c=[]
    for k,q in ((1,None),(2,None),(3,.06),(4,.3),(5,.45)): _,e,r,_=sweep(net,x,w,P=48,seed=k,rate0=q); c.append((e+(u-r100)/np.log(2),r.mean()))
    R_[w]=max(c); print(f'{w}: {R_[w][0]:.0f} bits, loss rate {R_[w][1]:.2f} (all starts {" ".join("%.0f"%v[0] for v in c)})',flush=True)
m=max(v[0] for v in R_.values()); print(f'season {sys.argv[2]}, videos {a} to {b-1}: within 411 bits of the best:',[w for w,v in R_.items() if v[0]>=m-411])
