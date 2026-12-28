"""Test 3a, third look: the five combinations that stayed, against 3,300 other starts of the second list.   $P $R/t3_five.py > $R/t3_five.txt"""
import sys; sys.argv=["t3_pairs.py","none"]; exec(open("analysis/rerun-shapes/t3_pairs.py").read().split('if __name__=="__main__":')[0]); rng=np.random.default_rng(10)
top=lambda o:max([v[0] for v in o.values()],default=0)
for a,b,nm in(("BRINE","LEE","xor rev"),("GOLDEN top left, first","DELOCK still","perm b by a"),("BRING","EL","perm a by b"),("NIL","BROTHER","xor rev"),("GOLDEN top left, first","DEPTH","prod")):
    A,B=Z[a].reshape(-1,3),Z[b].reshape(-1,3); own=[hits(pk(x[:300000])) for x in(A,B)]; n=min(len(A),len(B),300000); f=lambda y:top(news(dict(combos(A[:n],y[:n]))[nm],*own)); z=f(B); r=np.array([f(np.roll(B,int(k),0)) for k in rng.integers(200,len(B)-100,3300)]); print(f"{a} and {b}, {nm}: {z}; {(r>=z).sum()} of 3,300 other starts reach it (highest {r.max()})",flush=True)
