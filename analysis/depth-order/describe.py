"""What the ten joined sounds are made of. python3 -I describe.py WORKDIR"""
import sys,wave,numpy as np
w=wave.open(sys.argv[1]+"/joined.wav");x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float);R=44100;c=[tuple(map(float,l.split())) for l in open(sys.argv[1]+"/cuts.txt")]
k=np.zeros(len(x),bool)
for a,b in c:k[int(max(0,a-.08)*R):int((b+.08)*R)]=True
k[:4600]=True;n=8820;L=[];Q=[]
for a in range(0,len(x)-n,n//2):
    s=k[a:a+n]
    if s.all():L.append(x[a:a+n])
    elif not s.any():Q.append(x[a:a+n])
fr=np.fft.rfftfreq(n,1/R)
for nm,G in (("words",L),("pauses",Q)):
    P=np.mean([np.abs(np.fft.rfft(g*np.hanning(n)))**2 for g in G],0);t=P.sum();pk=[i for i in range(3,300) if P[i]==P[max(0,i-3):i+4].max()];pk.sort(key=lambda i:-P[i])
    print(nm,"pieces",len(G),"| loudness %.0f"%np.sqrt(np.mean([g.var() for g in G])),"| share of energy under 80, 80-200, 200-600, 600-2000, 2000+ Hz:",[round(float(P[(fr>=a)&(fr<b)].sum()/t),3) for a,b in ((0,80),(80,200),(200,600),(600,2000),(2000,23000))],"| strongest Hz",[int(fr[i]) for i in pk[:6]])
st=[a for a,b in c];print("word starts, gaps s:",np.round(np.diff(st),2).tolist(),"middle %.2f"%np.median(np.diff(st)),"| at full scale: %.2f%% of samples"%(100*(np.abs(x)>=32700).mean()))
