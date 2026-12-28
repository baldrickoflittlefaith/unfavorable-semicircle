"""Test 3a, second look, added after the first result: is a passing combination stronger than with the second list started elsewhere?   $P $R/t3_again.py > $R/t3_again.txt"""
import sys; sys.argv=["t3_pairs.py","none"]; exec(open("analysis/rerun-shapes/t3_pairs.py").read().split('if __name__=="__main__":')[0]); rng=np.random.default_rng(9)
names=[n for n in Z.files if n not in("GOLDEN","HARVEST")]; L={n:Z[n].reshape(-1,3) for n in names}; W=[n for n in names if len(L[n])>1000]; own={n:hits(pk(L[n][:300000])) for n in W}
P=[(a,b) for a,b in itertools.combinations(W,2) if not related(a,b)]+[("FOND bands","FOND lines"),("JALVINSACH even rows","JALVINSACH odd rows")]; t,F=lists(L,P,own); F=[f for f in F if f[5]]; print(len(F),"to look at"); stay=0
top=lambda o:max([v[0] for v in o.values()],default=0)
for z,a,b,nm,o,_ in F:
    n=min(len(L[a]),len(L[b]),300000); A,B=L[a][:n],L[b]; r=[]
    for _ in range(99):
        x=dict(combos(A,np.roll(B,int(rng.integers(200,len(B)-100)),0)[:n]))[nm]; r.append(top(news(x,own[a],own[b])))
        if r[-1]>=z: break
    if len(r)==99 and max(r)<z: stay+=1; print(f"STAYS {a} and {b}, {nm}: {z} at {o[:3]}; elsewhere middle {np.median(r):.1f}, highest {max(r):.1f}",flush=True)
print("stay:",stay,"of",len(F))
