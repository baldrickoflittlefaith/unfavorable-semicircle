"""1d: does the notes' height over the noise grow as copies are averaged? python growth.py copies.npz > growth.txt
Height = note strength (within 4%) minus the noise next to it, over that noise, as amplitude. Copies first set to the same loudness of the shared part."""
import sys,itertools,numpy as np; from lib import *; from pitch import NOTES
S,g,p=load(sys.argv[1]); S=S/g[:,None]; PIT={"a":50.9,"b":126.4,"c":52.9,"d":310.5,"e":153.7,"f":91.4,"g":311.3,"h":124.9,"i":34.5,"j":128,"k":88}
def spec(x): 
    o={}
    for n,a,b,_ in NOTES: y=x[int(a*R):int(b*R)]; y=y*np.hanning(len(y)); P=np.abs(np.fft.rfft(y,1<<17))**2/len(y); f=np.fft.rfftfreq(1<<17,1/R); c=PIT[n]; o[n]=(P[abs(f/c-1)<.04].mean(),P[(abs(f/c-1)>.09)&(f>c/1.33)&(f<c*1.33)].mean())
    return o
def ht(x): o=spec(x); return np.array([max(o[n][0]-o[n][1],0)/o[n][1] for n in PIT])
def slope(d): n=np.array(sorted(d)); return np.polyfit(np.log(n),np.log([d[k] for k in n]),1)[0]
print("A. over ALL the noise (shared by the copies or not), rms height over the 11 notes")
for nm,G in (("clean copies 2 4 5",[1,3,4]),("all seven",range(7)),("copies 1 3 6 7",[0,2,5,6])):
    d={n:np.sqrt(np.mean([ht(S[list(c)].mean(0)) for c in itertools.combinations(G,n)],0).mean()) for n in range(1,len(G)+1)}; print(" ",nm,{k:round(float(v),2) for k,v in d.items()},"grows as the number to the power %.2f"%slope(d))
print("B. over the PRIVATE noise only (what each average has that the clean copies 2 4 5 have not), copies 1 3 6 7"); ref=S[[1,3,4]].mean(0); so=spec(ref); d={}
for n in range(1,5):
    v=[]
    for c in itertools.combinations([0,2,5,6],n): r=spec(S[list(c)].mean(0)-ref); v.append([r[k][1]/(so[k][0]-so[k][1]) for k in PIT])
    v=np.array(v).mean(0); d[n]=np.sqrt(1/np.mean(v))
print("  ",{k:round(float(v),2) for k,v in d.items()},"grows as the number to the power %.2f"%slope(d))
print("C. shared noise: share of the noise next to the notes that all copies have"); r=spec(S[1]-S[3]); print("   copies 2 and 4: %.0f%%"%(100*(1-np.mean([r[k][1]/2/spec(S[1])[k][1] for k in PIT]))))
rng=np.random.default_rng(2); L=[]; a,b=int(3.5*R),int(32.5*R)
for _ in range(200): L.append(ht(np.concatenate([np.zeros(a),np.mean([np.roll(x[a:b],k) for x,k in zip(S,rng.integers(3*R,26*R,7))],0)])))
L=np.array(L); t=ht(S.mean(0)); print("D. luck, 200 slid averages (height as amplitude): note, right line-up, slid typical, slid highest, slid averages that reach it"); [print("   %s %.1f  %.1f  %.1f  %d"%(n,t[i]**.5,np.median(L[:,i])**.5,L[:,i].max()**.5,(L[:,i]>=t[i]).sum())) for i,n in enumerate(PIT)]
print("E. each split into two halves: lowest height of any note in either half (as amplitude)")
v=[]; 
for c in itertools.combinations(range(7),3): o=[q for q in range(7) if q not in c]; v.append((min(ht(S[list(c)].mean(0)).min(),ht(S[o].mean(0)).min())**.5,c))
print("   35 splits, lowest %.2f, typical %.2f"%(min(v)[0],np.median([x[0] for x in v])))
for c in ([1],[3],[4]): o=[q for q in (1,3,4) if q not in c]; print("   three known copies, %d against the others: "%(c[0]+1)+"  ".join("%s %.1f/%.1f"%(n,x**.5,y**.5) for n,x,y in zip(PIT,ht(S[c[0]]),ht(S[o].mean(0)))))
print("F. each copy alone (height as amplitude)"); print("   copy "+"     ".join(PIT)); [print("   %d  "%(j+1)+"  ".join("%4.1f"%v for v in ht(S[j])**.5)) for j in range(7)]
