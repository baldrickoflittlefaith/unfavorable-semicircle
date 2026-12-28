"""CRIMP: what lies between the pulses? mnat: the resting height is 11.48, the middle of the line end 13 and 10 (11.5).
Marks set before the run: a constant byte must rest at a whole number (11 or 12), 13 and 10 by turns at 11.50. The RAR copy
decides if its letters come within 0.1 of whole bytes and the resting height within 0.1 of 11.5 or of 11 or 12.
Second sign: 13 10 by turns at 10,000 a second is a tone of 5,000 Hz; one part in the sound (a cut at the limit) may remain at the edges.
Use: python3 crimp_base.py FILE..."""
import subprocess,sys,numpy as np
for p in sys.argv[1:]:
    w=128+128*np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-af","pan=mono|c0=c1","-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").astype(float)
    hi=w>45; e=np.flatnonzero(np.diff(np.r_[False,hi&(w<110),False].astype(int))).reshape(-1,2); e=e[(e[:,1]-e[:,0]>800)&(e[:,1]-e[:,0]<960)]
    H=np.array([np.median(w[a+200:b-200]) for a,b in e]); near=np.array([min((76,73,83,84),key=lambda q:abs(q-h)) for h in H])
    lows=[];halves=[]
    for (a,b),(c,d) in zip(e[:-1],e[1:]):
        if 1650<c-b<1880: lows.append(np.median(w[b+250:c-250])); m=(b+c)//2; halves.append((np.median(w[b+150:m-50]),np.median(w[m+50:c-150])))
    lows=np.array(lows); print(p.split("/")[-1],"pulses",len(H),"| letters",{int(q):(round(float(np.median(H[near==q])),2),int((near==q).sum())) for q in (76,73,83,84)})
    print("  resting height: middle %.3f, 10th to 90th in a hundred %.2f to %.2f; halves %.3f %.3f"%(np.median(lows),*np.percentile(lows,[10,90]),*np.median(halves,0)))
    # by stretch: time in the video
    t=e[:-1,1]/44100
    ok=np.array([1650<c-b<1880 for (a,b),(c,d) in zip(e[:-1],e[1:])]); tt=t[ok]
    for a,b in ((0,20),(20,40),(40,48),(48,57),(57,70),(70,90)):
        m=(tt>a)&(tt<b); h=(e[:,0]/44100>a)&(e[:,0]/44100<b)
        if m.sum(): print("   %2d to %2d s: rest %.2f (%d)  letters"%(a,b,np.median(lows[m]),m.sum()),{int(q):round(float(np.median(H[h&(near==q)])),2) for q in (76,73,83,84) if (h&(near==q)).any()})
    # tones near 5000 Hz in the rests
    seg=[w[b+300:b+300+1100] for (a,b),k in zip(e[:-1],ok) if k]; G=np.abs(np.fft.rfft(np.array(seg)*np.hanning(1100),4410)).mean(0)*2/550; f=np.arange(len(G))*10
    print("   height of tones in the rests:",{int(q):round(float(G[(f>=q-50)&(f<=q+50)].max()),3) for q in (3000,4000,4500,4700,4800,4900,5000,5100,5500)})
