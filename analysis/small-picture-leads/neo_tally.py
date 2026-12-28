"""Question 2: reads WORK/hits.npz.  python -B neo_tally.py WORK > neo_tally.txt"""
import sys,numpy as np
z=np.load(sys.argv[1]+"/hits.npz"); R,N,I,Q,S=z["res"],z["names"],z["info"],z["queries"],z["speeds"]; W=[l.rstrip("\n").split("\t") for l in open(sys.argv[1]+"/plants.tsv")]; nm=[n[4].split("/")[-1][:44] for n in N]; plant=np.array([n[0].startswith("plant") for n in N]); sp=S[I[:,1]]; cl=np.where(sp<.5,0,np.where(sp<=2,1,2)); C=("under 1/2","1/2 to 2","over 2"); MD=("tape","tempo"); DR=("forward","backward")
print("%d soundtracks with sound, %.1f hours"%((~plant).sum(),N[~plant][:,1].astype(float).sum()/3600))
neo=(I[:,0]<2)&(I[:,4]==0); up=(I[:,0]<2)&(I[:,4]==1); rnd=I[:,0]>=4; own=lambda j,k:N[j][4]==Q[k][1]
def tell(j,i,s): return "%.3f %s, %.3f times, %s, %s, at %.1f s, %s"%(R[j,i,s],Q[I[i,0]][0],sp[i],MD[I[i,2]],DR[I[i,3]],R[j,i,s+1],nm[j])
for s,lab in ((0,"three thirds in line"),(2,"best single third")):
    print("==",lab); lim=[]; ul=[]
    for c in range(3):
        u=R[~plant][:,up&(cl==c),s].max(); same=(abs(np.log(sp))<.03)&(I[:,2]==0)&(I[:,3]==0); v=[]
        for k in range(4,len(Q)):
            m=(I[:,0]==k)&(cl==c)&~same; js=[j for j in np.flatnonzero(~plant) if not own(j,k)]; v.append(R[js][:,m,s].max())
        lim.append(max(u,max(v))); ul.append(u); a=R[~plant][:,neo&(cl==c),s]; print("  speeds %s: NEO's best %.3f; upside down %.3f; random sections %s; targets of NEO above its upside-down copy: %d; above the random sections: %d"%(C[c],a.max(),u,np.round(v,3).tolist(),(a.max(1)>u).sum(),(a.max(1)>max(v)).sum()))
        T=np.where(neo&(cl==c))[0]; b=R[:,T,s].max(1); 
        for j in [j for j in np.argsort(-b) if not plant[j]][:5]: print("     ",tell(j,T[R[j,T,s].argmax()],s))
    f=0
    for j in np.flatnonzero(plant):
        w=[x for x in W if x[0]==N[j][0]][0][5]; q=float(w.split()[0]); T=np.where(neo&(abs(np.log(sp/q))<.03)&(I[:,2]==MD.index(w.split()[1]))&(I[:,3]==DR.index(w.split()[2])))[0]; i=T[R[j,T,s].argmax()]; ok=R[j,i,s]>ul[cl[i]]; f+=ok; print("   planted",w,"->",tell(j,i,s),"FOUND" if ok else "missed","(above the random sections too)" if R[j,i,s]>lim[cl[i]] else "")
    print("   planted found: %d of %d"%(f,plant.sum()))
    for k in (2,3):
        T=np.where((I[:,0]==k)&(I[:,4]==0)&(abs(np.log(sp))>.03))[0]; b=np.array([-1 if own(j,k) or plant[j] else R[j,T,s].max() for j in range(len(N))])
        for j in np.argsort(-b)[:4]: i=T[R[j,T,s].argmax()]; print("   known:",tell(j,i,s),"above NEO's upside-down limit" if R[j,i,s]>ul[cl[i]] else "")
