"""3 and 4: semitone grid, keys, beat. python scale.py copies.npz > scale.txt"""
import sys,numpy as np; from lib import *; from pitch import NOTES,cen; from pits import PIT
S,g,p=load(sys.argv[1]); M=avg(S,g,p,range(7)); rng=np.random.default_rng(3); st=lambda f:12*np.log2(f/440); nm="A A# B C C# D D# E F F# G G#".split()
def one(a,b,c):     # main tone and whole multiples 2-7 that stand 8 dB or more over the noise, weighted by height
    v=[]; 
    for r in range(1,8):
        if r*c<1700 and all(abs(r*c-z)>10 for z in(625,1250)):
            q,h,w=cen(M,a,b,r*c,.07 if r==1 else .035)
            if r==1 or (h>=8 and abs(1200*np.log2(q/r/c))<=25): v.append((q/r,10**(h/10),r))
    w=np.array([x[1] for x in v]); return np.exp((np.log([x[0] for x in v])*w).sum()/w.sum()),[x[2] for x in v]
N=[]; print("note  Hz (main tone and overtones together)  nearest note at A=440 and cents off | error in cents: from its own width and length | slide, second half minus first")
for n,a,b,_ in NOTES:
    c,use=one(a,b,PIT[n]); _,h,w=cen(M,a,b,c); err=1200/np.log(2)*w/c/np.sqrt(max(1,2*w*2*(b-a))); m=(a+b)/2; sl=1200*np.log2(one(m,b,c)[0]/one(a,m,c)[0]); s=st(c); k=round(s); N.append((n,c,err)); print("  %s %7.2f  %s%d %+3.0f | %.0f | %+.0f  (tones used: %s times)"%(n,c,nm[k%12],(k+57)//12,100*(s-k),err,sl,use))
print("typical error %.0f cents"%np.median([x[2] for x in N])); f0=N[0][1]; print("relative to the first note, in semitones:"," ".join("%s %+.2f"%(n,12*np.log2(c/f0)) for n,c,_ in N))
def grid(v): return abs(np.exp(2j*np.pi*np.asarray(v)).mean(-1))
for tol in (25,60):
    D=[]
    for n,c,_ in sorted(N,key=lambda x:x[1]):
        if D and 1200*np.log2(c/D[-1][-1])<=tol: D[-1].append(c)
        else: D.append([c])
    P=np.array([np.exp(np.mean(np.log(d))) for d in D]); s=st(P); r=grid(s); rd=grid(rng.random((100000,len(P)))); print("\nSCALE, pitches within %d cents counted once: %d pitches %s\n  fit to an even semitone grid %.2f; random sets typical %.2f, 99 in 100 under %.2f; %.0f%% of random sets do as well"%(tol,len(P),P.round(1),r,np.median(rd),np.quantile(rd,.99),100*(rd>=r).mean()))
    off=np.angle(np.exp(2j*np.pi*s).mean())/2/np.pi; pc={int(x)%12 for x in np.round(s-off)}; print("  on the best grid (%+.0f cents): %s"%(100*off,sorted(nm[x] for x in pc)))
    maj={0,2,4,5,7,9,11}; mn={0,2,3,5,7,8,10}; print("  scales holding all of them:",[nm[k]+t for k in range(12) for t,q in((" major",maj),(" minor",mn)) if pc<={(k+x)%12 for x in q}])
T=np.array([4.38,6.92,8.36,11.89,14.19,16.39,18.66,20.89,22.71,27.03,29.45]); per=np.exp(np.arange(np.log(.25),np.log(3),.002))
def beat(T): v=abs(np.exp(2j*np.pi*T[None]/per[:,None]).mean(1)); return v.max(),per[v.argmax()]
r=beat(T); mg=np.diff(T).min(); L=[]
while len(L)<3000:
    x=np.sort(rng.uniform(T[0],T[-1],len(T)-2)); x=np.r_[T[0],x,T[-1]]
    if np.diff(x).min()>=.75*mg: L.append(beat(x)[0])       # same smallest gap, less a quarter so that enough sets exist
L=np.array(L); print("\nBEAT, gaps between starts",np.diff(T).round(2),"\n  best step %.2f s, fit %.2f; random starts typical %.2f, 99 in 100 under %.2f; %.0f%% do as well"%(r[1],r[0],np.median(L),np.quantile(L,.99),100*(L>=r[0]).mean()))
