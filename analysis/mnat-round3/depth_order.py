"""1p: the order of DEPTH's 100 pieces from the relation of .NET's generator.  Use: python3 -B depth_order.py LONG_CLIPS.npz LONG_SND.npz OUT.npy > depth_order.txt"""
import sys,csv,numpy as np
z,s=np.load(sys.argv[1],allow_pickle=True),np.load(sys.argv[2],allow_pickle=True); lab=s["label"]; num=np.array([int(r["depth_number"]) if r["depth_number"].lstrip("-").isdigit() else -1 for r in csv.DictReader(open("analysis/depth/clips.tsv"),delimiter="\t") if r["file"]=="long"])
print("clips",len(lab),len(num),"sounds",lab.max()+1); v=np.full(num.max()+1,-1); k=(lab>=0)&(num>=0); v[num[k]]=lab[k]; Q=100; g=np.random.default_rng(4); print("numbers",len(v),"with a piece",int((v>=0).sum()))
def tri(i,j,lo=0,hi=10**9): t=np.arange(max(i,j),len(v)); t=t[(t>=lo)&(t<hi)]; m=(v[t]>=0)&(v[t-i]>=0)&(v[t-j]>=0); t=t[m]; return v[t],v[t-i],v[t-j]
def solve(T,rest=60,it=150):                              # phases for the pieces that make e(a)-e(b)+e(c) point one way: each phase is set from all the others in turn
    a,b,c=T; n=len(a); best=(0,None)
    for _ in range(rest):
        x=np.exp(2j*np.pi*g.random(Q)); 
        for _ in range(it):
            p=x[a]*x[b].conj()*x[c]; m=p.sum(); m/=abs(m)+1e-9; y=np.zeros(Q,complex); np.add.at(y,a,m*(x[b]*x[c].conj())); np.add.at(y,c,m*(x[b]*x[a].conj())); np.add.at(y,b,m.conjugate()*x[a]*x[c]); y=y/(np.abs(y)+1e-9); x=y
        r=abs((x[a]*x[b].conj()*x[c]).sum())/n
        if r>best[0]: best=(r,x)
    return best
T=tri(55,34); r,x=solve(T); print("55 and 34:",len(T[0]),"triples, mean arrow",round(r,3),"; arrow times root n",round(r*len(T[0])**.5,1),flush=True)
print("other distances:",[(i,j,round(solve(tri(i,j),20)[0],3)) for i,j in ((54,34),(55,33),(47,20),(60,31),(40,12))],flush=True)
half=len(v)//2; ra,xa=solve(tri(55,34,0,half)); rb,xb=solve(tri(55,34,half)); same=max(abs((xa*xb.conj()*np.exp(-1j*0)).sum()),abs((xa*xb).sum()))/Q; print("halves:",round(ra,3),round(rb,3),"agreement of the two circles",round(same,3))
ph=np.angle(x)/(2*np.pi)*Q; o=np.argsort(ph); 
known=[[36,45,51,52,95,26,71,48,6,1],[18,82,30,97,13,68],[76,54,39,34],[56,64,38,60,50],[11,47]]; at=np.empty(Q,int); at[o]=np.arange(Q)
print("order round the circle (pieces 1 to 100):",[int(a)+1 for a in o]); print("steps between known neighbours on the circle:",[[int((at[b-1]-at[a-1]+50)%100-50) for a,b in zip(r,r[1:])] for r in known]); np.save(sys.argv[3],np.array([v.tolist()+[-9]+ph.tolist()],dtype=object),allow_pickle=True)
