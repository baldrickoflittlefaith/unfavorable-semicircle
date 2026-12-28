"Marks, from the fits. usage: score.py FOLDER"
import sys, glob, json, math, numpy as np
from lib import km
D=sys.argv[1]; PROJ=("equal-area","plate carree","Mercator","conic","orthographic","polar N","polar S"); H=("all","left","right","upper","lower","q1","q2","q3","q4"); TN=("A red, clumps out","B red","C lit","D lines")
def load(f): z=np.load(f); return dict(zip(z["keys"].tolist(),z["rows"]))
def ang(r): return (math.degrees(r[8])+(180 if r[3] in (1,3) else 0)+180)%360-180
def same(a,b):
    w=math.exp(a[7]); return km(a[5],a[6],b[5],b[6])<.15*w and abs(a[7]-b[7])<math.log(1.15) and abs((ang(a)-ang(b)+180)%360-180)<=10 and (a[3]>1)==(b[3]>1)
def held(F,n,t,k): v=[F[f"top|{n}|{t}|{h}|{k}"][1] for h in (1,2,3,4)]; return np.mean([max(x,-1) for x in v]),v
def agree(F,n,t,k): a=F[f"top|{n}|{t}|0|{k}"]; return [h for h in (1,2,3,4) if same(a,F[f"top|{n}|{t}|{h}|{k}"])]
def say(r): return f"{((math.degrees(r[5])+180)%360)-180:.1f} E {math.degrees(r[6]):.1f} N, {math.exp(r[7]):.0f} km wide, turned {ang(r):.0f}{', mirrored' if r[3]>1 else ''}, {PROJ[int(r[2])]}, red = {'land' if r[4]>0 else 'sea'}"
E=load(f"{D}/earth-fit.npz"); Ws=[load(f) for f in sorted(glob.glob(f"{D}/w*-fit.npz"))]; O=load(f"{D}/others-fit.npz"); on=sorted({k.split("|")[1] for k in O})
print("invented worlds:",len(Ws))
for k in ("rigid","bent"):
    print("\n==",k)
    for t in range(4):
        a=E[f"top|PANEL|{t}|0|{k}"]; w=np.array([x[f"top|PANEL|{t}|0|{k}"][0] for x in Ws]); hm,hv=held(E,"PANEL",t,k); hw=np.array([held(x,"PANEL",t,k)[0] for x in Ws]); ho=[held(O,n,t,k)[0] for n in on]; ag=agree(E,"PANEL",t,k)
        print(f"{TN[t]}: Earth {a[0]:.3f}; invented median {np.median(w):.3f}, highest {w.max():.3f}, {np.sum(w>=a[0])} of {len(w)} as good. Held out {hm:.3f} ({' '.join(f'{v:.2f}' for v in hv)}); invented median {np.median(hw):.3f} highest {hw.max():.3f}; other panels highest {max(ho):.3f}. Half fits at the same place: {[H[h] for h in ag]}; in invented worlds {[len(agree(x,'PANEL',t,k)) for x in Ws]}")
        print("   place:",say(a)); 
        one=a[0]>w.max(); two=hm>max(hw.max(),max(ho)); print("   marks: whole",one,"| held out",two,"| halves agree",len(ag)>=2,"->","FITS" if one and two and len(ag)>=2 else "no")
    for n in on: print("  other panel",n,"whole",[round(float(O[f'top|{n}|{t}|0|{k}'][0]),3) for t in range(4)],"held out",[round(float(held(O,n,t,k)[0]),3) for t in range(4)])
    for q in range(5,9): print("  quarter",H[q],[(round(float(E[f'top|PANEL|{t}|{q}|{k}'][0]),3),f"{sum(x[f'top|PANEL|{t}|{q}|{k}'][0]>=E[f'top|PANEL|{t}|{q}|{k}'][0] for x in Ws)} of {len(Ws)} as good") for t in range(4)])
    print(" EUROPE window")
    for t in range(4):
        a=E[f"europe|PANEL|{t}|0|{k}"]; w=np.array([x[f"europe|PANEL|{t}|0|{k}"][0] for x in Ws]); print(f"  {TN[t]}: {a[0]:.3f}; same window of invented worlds: median {np.median(w):.3f}, highest {w.max():.3f}, {np.sum(w>=a[0])} of {len(w)} as good;",say(a) if a[0]>0 else "none","PASS" if a[0]>w.max() else "fail")
T=json.load(open("analysis/golden-map/drawn-truth.json")); F=load(f"{D}/drawn-fit.npz")
print("\n== drawn maps (ours), target A: score; held out; found by whole, halves, quarters")
for n,v in T.items():
    tr=np.zeros(13); tr[5],tr[6],tr[7],tr[8]=math.radians(v["lon"]),math.radians(v["lat"]),math.log(v["wide"]),math.radians(v["turn"])
    for k in ("rigid","bent"): print(f"{n} {v['wide']} km {k}: {F[f'top|{n}|0|0|{k}'][0]:.3f}; {held(F,n,0,k)[0]:.3f};",[H[h] for h in range(9) if same(tr,F[f"top|{n}|0|{h}|{k}"])], "| D",[H[h] for h in range(9) if same(tr,F[f"top|{n}|3|{h}|{k}"])])
print("\n== Europe window, held out (added 24 December)")
G=load(f"{D}/earth-europe.npz"); GW=[load(f) for f in sorted(glob.glob(f"{D}/w*-europe.npz"))]
for k in ("rigid","bent"):
    for t in range(3):
        f=lambda F: float(np.mean([max(F[f"europe|PANEL|{t}|{h}|{k}"][1],-1) for h in (1,2,3,4)])); a=G[f"europe|PANEL|{t}|0|{k}"]; v=f(G); w=np.array([f(x) for x in GW])
        print(k,TN[t],f"held out {v:.3f}",[round(float(G[f'europe|PANEL|{t}|{h}|{k}'][1]),2) for h in (1,2,3,4)],f"invented median {np.median(w):.3f} highest {w.max():.3f}; halves at the place of the whole:",[H[h] for h in (1,2,3,4) if same(a,G[f"europe|PANEL|{t}|{h}|{k}"])],"PASS" if v>max(w.max(),.5) else "fail")
print("\n== drawn lines (ours), target D: score, found by")
F=load(f"{D}/dlines-fit.npz")
for n,v in json.load(open("analysis/golden-map/drawn-lines-truth.json")).items():
    tr=np.zeros(13); tr[5],tr[6],tr[7],tr[8]=math.radians(v["lon"]),math.radians(v["lat"]),math.log(v["wide"]),math.radians(v["turn"])
    for k in ("rigid","bent"): print(n,v["wide"],"km",k,round(float(F[f"top|{n}|3|0|{k}"][0]),3),"held out",round(float(held(F,n,3,k)[0]),3),[H[h] for h in range(5) if same(tr,F[f"top|{n}|3|{h}|{k}"])])
