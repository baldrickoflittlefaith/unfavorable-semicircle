"""B1 and B2. python grids.py plays.tsv edges.txt > grids.txt    Fixed list of comparisons in CHECKS.txt. The first series only (15 plays from 0:09:44 to 2:08:45)."""
import sys,numpy as np; rng=np.random.default_rng(5); M=100000
T=[(z[0],*map(float,z[1:])) for z in (l.rstrip("\n").split("\t") for l in open(sys.argv[1]) if l[:4] in ("earl","late")) if float(z[2])-float(z[1])>10 and float(z[4])-float(z[3])>10]
D=np.array([list(map(float,l.split("\t"))) for l in open(sys.argv[2]) if l[0].isdigit()]); S=D[:,1]; L=D[:,2:4].mean(1); E=S+L; d=D[:,4]-S; print("15 long plays, second series later by %.4f s (spread %.4f); %d tone plays"%(np.median(d),d.std(),len(T)))
res=[]
def near(t,g): r=np.mod(t,g); return np.minimum(r,g-r).mean(-1)/g
def test(nm,t,g):
    v=near(t,g); u=near(t+rng.uniform(0,g,(M,1)),g); p1=(u<=v).mean(); z=lambda q: np.abs(np.exp(2j*np.pi*q/g).mean(-1)); a=z(t); p2=(z(rng.uniform(0,g,(M,len(t))))>=a).mean(); res.append((p1,nm+" on whole %.4g s"%g)); res.append((p2,nm+" at one phase of %.4g s"%g)); print("%-22s grid %7.4g s: mean distance %.3f of a step (even: 0.25), p %.3f | shared phase %.2f, p %.3f"%(nm,g,v,p1,a,p2))
for g in (1/15,1/14,1,2,5,10,50): test("starts",S,g)
for g in (1,2,5,10,50): test("ends",E,g)
for g in (1,2,5,10,50): test("lengths",L,g)
for g in (1,2,5,10,50): test("tone plays, starts",np.array([z[1]+max(z[3],0) for z in T]),g)
for g in (1,2,5,10,50): test("tone plays, ends",np.array([z[2] for z in T]),g)
def edges(nm,t,e,span,wrap):
    f=lambda q: np.abs(np.mod(q,wrap)[...,None]-e).min(-1).mean(-1) if wrap else np.abs(q[...,None]-e).min(-1).mean(-1)
    v=f(t); u=np.array([f(np.mod(t+s,span)) for s in rng.uniform(0,span,20000)]); p=(u<=v).mean(); res.append((p,nm)); print("%-22s mean distance to the nearest edge %.2f s, p %.3f"%(nm,v,p))
H=np.array([0,2,38,136,288,320,330,626,700])*50.; V=np.array([0,374,632,700])/14.
for n,t in (("starts",S),("ends",E)): edges(n+", level edges",t,H,35000,None); edges(n+", upright edges",t,V,50,50)
print("distance of the series: %.4f s = %.4f rows of 50 s = %.3f pictures at 14 a second = %.3f at 15"%(np.median(d),np.median(d)/50,np.median(d)*14,np.median(d)*15))
res.sort(); print("%d comparisons; smallest p: "%len(res)+"; ".join("%.4f %s"%r for r in res[:5])+"; mark %.4f"%(.05/58))
print("B2")
def rule(nm,v):
    v=np.asarray(v); k=np.arange(len(v)); 
    a=np.polyfit(k,v,1); r1=np.abs(np.polyval(a,k)/v-1); b=np.polyfit(k,np.log(v),1); r2=np.abs(np.exp(np.polyval(b,k))/v-1); r3=np.abs(v.mean()/v-1); print("%-34s constant step: misses middle %.0f%%, worst %.0f%% | constant ratio (%.2f): %.0f%%, %.0f%% | all equal: %.0f%%, %.0f%%"%(nm,100*np.median(r1),100*r1.max(),np.exp(b[0]),100*np.median(r2),100*r2.max(),100*np.median(r3),100*r3.max()))
rule("lengths",L); G=np.diff(S); rule("start to next start",G); rule("end to next start",S[1:]-E[:-1])
print("steps between lengths: "+" ".join("%.1f"%u for u in np.diff(L))); print("ratios: "+" ".join("%.2f"%u for u in L[1:]/L[:-1])); print("start to start: "+" ".join("%.1f"%u for u in G)); print("end to next start: "+" ".join("%.1f"%u for u in S[1:]-E[:-1]))
