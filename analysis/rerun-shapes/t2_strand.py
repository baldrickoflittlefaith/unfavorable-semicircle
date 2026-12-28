"""The lead in test 2: rows of 847 in STRAND's lower half?   $P $R/t2_strand.py > $R/t2_strand.txt"""
import sys; sys.argv=["t2_orders.py","none"]; exec(open("analysis/rerun-shapes/t2_orders.py").read().split('if __name__=="__main__":')[0])
a=np.load("analysis/shared-sources/set.npz")["STRAND"].astype(float); z=lambda x:(lambda y:np.array([0]*9+[float((y[:-w]*y[w:]).sum()/(len(y)-w)**.5) for w in range(9,1600)]))(white(x))
for n,x in [("upper half",a[:249])]+[("lower half",a[249:])]+[(f"lower, fifth {k+1}",a[249:].reshape(-1,3)[k*29950:(k+1)*29950]) for k in range(5)]:
    v=z(x.reshape(-1,3)); o=np.argsort(-v)[:5]; print(f"{n:16s} at 847: {v[847]:5.1f} | at 599: {v[599]:5.1f} | best five widths",[(int(i),round(v[i],1)) for i in o])
