"""4, third part: every double thump in the two averaged tone recordings. python thumps3.py WORK > thumps3.txt   (after maintones.py)"""
import sys,json,numpy as np; from scipy.signal import butter,sosfiltfilt,hilbert,find_peaks
R=8820; M=json.load(open("main.json")); rng=np.random.default_rng(5); P=5.5675; AL=[]
for nm in ("early","late"):
    z=np.load(sys.argv[1]+"/avg_%s.npz"%nm)["avg"].astype(float); z=np.r_[np.zeros(R),z]; e=np.abs(hilbert(sosfiltfilt(butter(3,(118,155),"band",fs=R,output="sos"),z)))**2; w=np.hanning(int(.1*R)); s=np.sqrt(np.convolve(e,w/w.sum(),"same"))[::88]; q=.00997732
    g=int(.49/q); T=np.zeros(int(1.2/q)); one=np.hanning(int(.16/q)); c=int(.35/q); 
    for k in (c,c+g): T[k-len(one)//2:k-len(one)//2+len(one)]+=one
    T-=T.mean(); sc=np.array([np.corrcoef(T,s[i:i+len(T)])[0,1] if s[i:i+len(T)].std()>0 else 0 for i in range(len(s)-len(T))]); p,_=find_peaks(sc,height=.85,distance=int(1/q)); t=(p+c)*q-1; k=t<174.8; t=t[k]; d=np.diff(t)
    print("%s: %d double thumps; first of each pair at (s): %s"%(nm,len(t)," ".join("%.2f"%u for u in t))); print("  steps between them: "+" ".join("%.2f"%u for u in d)); g=abs(d-P)<.05; print("  steps within 0.05 s of %.4f: %d, mean %.4f, spread %.4f"%(P,g.sum(),d[g].mean(),d[g].std()))
    s1=sc*0; one1=np.zeros(int(1.0/q)); 
    # single thumps: gap between the two of a pair
    gp=[]
    for u in t:
        i=int((u+1)/q); a=i-8+s[i-8:i+9].argmax(); b=i+int(.5/q)-8+s[i+int(.5/q)-8:i+int(.5/q)+9].argmax(); gp.append((b-a)*q)
    print("  gap inside a pair: middle %.3f s, spread %.3f"%(np.median(gp),np.std(gp)))
    f,Pw=np.fft.rfftfreq(1<<16,1/R),0
    for u in t: 
        for v in (0,.49): i=int((u+1+v-.06)*R); Pw=Pw+np.abs(np.fft.rfft(z[i:i+int(.12*R)]*np.hanning(int(.12*R)),1<<16))**2
    k=(f>90)&(f<200); print("  pitch of the thumps %.0f Hz"%f[k][Pw[k].argmax()])
    # phase of tone starts in the stretch where the step holds
    for x in M[nm]:
        i=np.searchsorted(t,x["a"])-1
        if 0<=i<len(d) and abs(d[i]-P)<.05: AL.append((x["a"]-t[i])/P%1)
AL=np.array(AL); r=abs(np.exp(2j*np.pi*AL).mean()); L=np.abs(np.exp(2j*np.pi*rng.random((20000,len(AL)))).mean(1)); print("tone starts in the thump cycle: %d starts, mean arrow %.2f, random starts reach it in %.0f%%"%(len(AL),r,100*(L>=r).mean()))
L=json.load(open("layers.json")); import re
C=[(float(a),float(b)) for a,b in re.findall(r"^ +([\d.]+) to +([\d.]+) s, +\d+ thumps",open("thumps2.txt").read(),re.M)]; o=[c for c in C if not any(a-3<=c[0] and c[1]<=b+3 for g in L[1:] for a,b,_ in g)]; print("chains of thumps in HARVEST: %d; outside the plays of the two tone recordings: %d %s"%(len(C),len(o),o))
x=np.fromfile(sys.argv[1]+"/h1.f32",np.float32); e=np.array([x[i:i+1000].std() for i in range(0,len(x)-1000,1000)]); q=np.flatnonzero(e<100); print("silent seconds: %d, the last sound at %d s"%(len(q),np.flatnonzero(e>=100)[-1]+1))
