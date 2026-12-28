"""2: main tones, pitches that come back, semitone grid, repeated sequences, fixed pitches and step lengths. python maintones.py WORK > maintones.txt   (after tones.py; also main.json)"""
import sys,json,numpy as np; O=json.load(open("tones.json")); rng=np.random.default_rng(3); R=8820; M={}
TH={}
for nm in ("early","late"):
    z=np.load(sys.argv[1]+"/avg_%s.npz"%nm)["avg"].astype(float); from scipy.signal import butter,sosfiltfilt,hilbert,find_peaks
    e=np.abs(hilbert(sosfiltfilt(butter(3,(118,155),"band",fs=R,output="sos"),z)))**2; w=np.hanning(int(.1*R)); s=np.convolve(e,w/w.sum(),"same"); bg=np.convolve(e,np.ones(int(1.5*R))/(1.5*R),"same"); p,_=find_peaks(s/bg,height=3.2,distance=int(.3*R)); TH[nm]=p/R
    print(nm,"single thumps at (s):",TH[nm].round(2).tolist())
    c=[q for q in O[nm] if not 590<q["f"]<660 and not q["over"] and (q["st"]=="SURE" or q["db"]>=13) and not(128<q["f"]<145 and q["b"]-q["a"]<1.75 and any(q["a"]-.1<t<q["b"]+.1 for t in TH[nm])) and q["a"]<173.5]   # the handshake, a known other sound, starts at 173.8 s of the early one
    c.sort(key=lambda q:-q["db"]); k=[]
    for q in c:
        if not any(min(q["b"],o["b"])-max(q["a"],o["a"])>.5*(q["b"]-q["a"]) for o in k): k.append(q)
    for q in k:      # finer pitch
        y=z[int(q["a"]*R):int(q["b"]*R)]; y=y*np.hanning(len(y)); P=np.abs(np.fft.rfft(y,1<<17))**2; f=np.fft.rfftfreq(1<<17,1/R); u=(f>q["f"]*.95)&(f<q["f"]*1.05); W=np.clip(P[u]-2*np.median(P[(f>q["f"]/1.33)&(f<q["f"]*1.33)]),0,None); q["f"]=float((f[u]*W).sum()/W.sum())
    M[nm]=sorted(k,key=lambda q:q["a"]); print("%s: %d main tones"%(nm,len(k)))
    for n,q in enumerate(M[nm]): print("  %2d  %6.1f to %6.1f s  %5.1f s  %6.1f Hz  slide %+4.0f cents  %4.1f dB  %s"%(n+1,q["a"],q["b"],q["b"]-q["a"],q["f"],q["slide"],q["db"],q["st"].lower()))
json.dump(M,open("main.json","w")); A=M["early"]+M["late"]; f=np.array([q["f"] for q in A]); d=np.array([q["b"]-q["a"] for q in A]); db=np.array([q["db"] for q in A])
print("\nall: %d tones, %.0f to %.0f Hz; length middle %.1f s (%.1f to %.1f); size of slide, middle %.0f cents"%(len(f),f.min(),f.max(),np.median(d),d.min(),d.max(),np.median(np.abs([q["slide"] for q in A]))))
def dist(v):
    o=[]; 
    for x in sorted(v): 
        if not o or 1200*np.log2(x/o[-1][-1])>30: o.append([x])
        else: o[-1].append(x)
    return np.array([np.exp(np.mean(np.log(g))) for g in o]),[len(g) for g in o]
def arrow(v): return abs(np.exp(2j*np.pi*12*np.log2(v)).mean(-1))
for name,sel in (("all",db>0),("sure ones",np.array([q["st"]=="SURE" for q in A])),("over 15 dB",db>=15),("lengths over 2 s",d>=2)):
    v,n=dist(f[sel]); r=arrow(v); L=arrow(np.exp(rng.uniform(np.log(40),np.log(480),(100000,len(v))))); ph=np.angle(np.exp(2j*np.pi*12*np.log2(v/440)).mean())/2/np.pi*100
    print("semitone grid, %s: %d different pitches, fit %.2f, random sets fit as well in %.2f%%; grid sits %+.0f cents from A = 440"%(name,len(v),r,100*(L>=r).mean(),ph))
v,n=dist(f); print("pitches and how often:", ", ".join("%.1f x%d"%q for q in zip(v,n)))
# fixed pitches: share of the tones covered by the best 8 windows of 1.5% either side
def cover(v,k=8):
    x=np.sort(np.log(v)); left=np.ones(len(x),bool); c=0
    for _ in range(k):
        b=max((((x>=a)&(x<=a+.03)&left).sum(),i) for i,a in enumerate(x)); g=(x>=x[b[1]])&(x<=x[b[1]]+.03)&left; c+=g.sum(); left&=~g
    return c/len(x)
c=cover(f); L=np.array([cover(np.exp(rng.uniform(np.log(f.min()),np.log(f.max()),len(f)))) for _ in range(2000)]); print("best 8 pitches (1.5%% either side) hold %.0f%% of the tones (90%% needed); random pitches %.0f%% on average, as many in %.1f%% of sets"%(100*c,100*L.mean(),100*(L>=c).mean()))
def step(d): S=np.arange(.4,2.5,.01); return max((abs(np.exp(2j*np.pi*d/s).mean()),s) for s in S)
q=step(d); L=[step(rng.uniform(d.min(),d.max(),len(d)))[0] for _ in range(1000)]; print("lengths as whole steps: best fit %.2f at %.2f s, random lengths fit as well in %.0f%%"%(q[0],q[1],100*np.mean(np.array(L)>=q[0])))
# sequences: 4 or more in a row with the same pitch steps (50 cents each) and lengths in one ratio (15%)
def seq(X,Y,same):
    o=[]
    for i in range(len(X)-3):
        for j in range(len(Y)-3):
            if same and j<=i: continue
            n=0; r=[]
            while i+n<len(X) and j+n<len(Y):
                if abs(1200*np.log2(X[i+n][0]/X[i][0]*Y[j][0]/Y[j+n][0]))>50: break
                r.append(np.log(X[i+n][1]/Y[j+n][1])); 
                if max(r)-min(r)>.3: break
                n+=1
            if n>=3: o.append((n,i+1,j+1))
    return sorted(o,reverse=True)
E,T=[[(q["f"],q["b"]-q["a"]) for q in M[k]] for k in ("early","late")]; tot=0
for a,b,s in ((E,E,1),(T,T,1),(E,T,0)):
    g=seq(a,b,s); l=[]
    for _ in range(1000): p=[a[i] for i in rng.permutation(len(a))]; h=seq(p,p if s else b,s); l.append(h[0][0] if h else 2)
    print("same steps in a row: longest %s; shuffled orders reach 4 in %.1f%%"%(g[:3] or "under 3",100*np.mean(np.array(l)>=4)))
