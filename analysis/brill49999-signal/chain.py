from sym import *
f=int(np.load(S+"first.npy"))-5.25
v=[]
for r0 in range(0,620,62):
    a=max(0,r0-40); w,s=fit(f,142 if a+142<625 else 625-a,a); v.append(read(w,f,62,r0)); print(r0,"rms",round(s,1),end="; ")
v=np.concatenate(v); np.save(S+"tab.npy",v); print()
R=lambda a:abs(np.exp(2j*np.pi*a/256).mean()); rng=np.random.default_rng(0)
for name,g in (("lo[i+1]-lo[i]-size[i]",lambda u,k:u[1:,28]-u[:-1,28]-u[k,24][:-1]),("lo[i]-lo[i+1]-size[i+1]",lambda u,k:u[:-1,28]-u[1:,28]-u[k,24][1:])):
    for lo in range(0,600,100):
        u=v[lo:lo+100]; c=[R(g(u,rng.permutation(len(u)))) for _ in range(500)]; print(name,lo,"R %.3f, shuffled max %.3f"%(R(g(u,np.arange(len(u)))),max(c)))
np.set_printoptions(linewidth=250); print(np.round(v[[0,1,2,3,4,5,6,7,8,14,15,16,17,18,19,20,21,22]]).astype(int))
