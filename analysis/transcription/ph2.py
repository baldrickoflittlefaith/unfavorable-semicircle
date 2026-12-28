import sys,json,csv,pickle,subprocess,numpy as np
S,V=sys.argv[1:]; seg={s["letter"]:s for s in json.load(open(V+"/segments.json"))}; x=np.load(S+"/ph/x.npy"); sr=16000
A,lab,mem,path=pickle.load(open(S+"/clips.pkl","rb")); H={}
for r in csv.DictReader(open(V+"/../../transcripts/retranscribed.csv",encoding="utf-8")):
    if len(r["transcript"])==1 and r["status"] in("confirmed","corrected","filled"): H.setdefault(r["transcript"],set()).add(r["audio_md5"])
fr=np.fft.rfftfreq(1024,1/sr); W=400; win=np.hanning(W)
def P(a,h=80): return np.abs(np.fft.rfft(np.stack([a[i:i+W]*win for i in range(0,len(a)-W,h)]),1024))**2
def bd(p,a,b): return 10*np.log10(p[...,(fr>=a)&(fr<b)].mean(-1)+1e-12)
print("== other encodes: dB in 1800-2500 / 2500-3500 relative to 100-1000, vowel only"); al={}
for c in "BCDEGPTVZ3QU2HN":
    s=seg[c]; a=x[int((s["start"]-.1)*sr):int((s["start"]+.7)*sr)]; out=[]; vs=[]
    def m(v): p=P(v)[20:70].mean(0); return round(bd(p,1800,2500)-bd(p,100,1000)),round(bd(p,2500,3500)-bd(p,100,1000))
    out.append(m(a))
    for h in H[c]:
        y=A.get(h)
        if y is None: continue
        n=1<<18; q=np.fft.irfft(np.fft.rfft(y,n)*np.conj(np.fft.rfft(a,n)),n); k=int(np.abs(q).argmax())
        if k+len(a)>len(y) or np.abs(q[k])/np.linalg.norm(a)/np.linalg.norm(y[k:k+len(a)])<.95: continue
        y=y[k:k+len(a)]*np.sign(q[k]); y=y/np.linalg.norm(y)*np.linalg.norm(a); out.append(m(y)); vs.append(y)
    al[c]=np.mean([a]+vs,0); print(c,out)
def f0(a,t):
    w=a[int(t*sr)-320:int(t*sr)+320]; w=(w-w.mean())*np.hanning(len(w)); 
    R=np.fft.irfft(np.abs(np.fft.rfft(w,4096))**2)[:400]; R=R/R[0]; k=40+int(R[40:270].argmax()); return round(sr/k) if R[k]>.4 else 0
print("== t=0 is vowel onset (steepest rise 300-900 Hz). voiced-lead ms, rise ms, f0 at 20..200 ms, low band 80-250 dB before onset, 900-1700 Hz level re 200-600 Hz at 0,20,40,60,100,150 ms, F1 peak track, vowel ms")
for c in "BPVGZ3CDETQU2WHA8JKNM":
    a=al.get(c); s=seg[c]
    a=x[int((s["start"]-.35)*sr):int((s["start"]+.9)*sr)] 
    p=P(a,40); t=(np.arange(len(p))*40+W/2)/sr; e=bd(p,300,900); lo=bd(p,80,250); mx=e.max()
    on=int(np.flatnonzero(e>mx-12)[0]); T=t[on]; at=lambda ms:min(len(p)-1,max(0,on+int(ms/2.5)))
    j=on
    while j>0 and lo[j]>lo.max()-30: j-=1
    r=on
    while e[r]<mx-3: r+=1
    f1=[int(fr[(fr>=200)&(fr<1000)][np.convolve(np.log(p[at(k)]+1e-12),np.ones(17)/17,"same")[(fr>=200)&(fr<1000)].argmax()]) for k in(0,30,60,100,160)]
    end=on+int(np.flatnonzero(e[on:]>mx-20)[-1])
    print(c,"lead",round((on-j)*2.5),"rise",round((r-on)*2.5),"f0",[f0(a,T+k/1000) for k in(20,40,60,90,130,200)],"pre",[round(lo[at(-k)]-lo.max()) for k in(100,70,40,20)],"mid",[round(bd(p[at(k)],900,1700)-bd(p[at(k)],200,600)) for k in(0,20,40,60,100,150)],"F1",f1,"dur",round((end-on)*2.5))
