"""Edges of all sounds, and the gap at the TUNING joins only, from 574016. python3 -I gap.py EDGES.npz 574016.mp4"""
import sys,subprocess,numpy as np
z=np.load(sys.argv[1]);m=z['med'];P=int(z['PRE']);R=44100
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[2],"-vn","-ac","1","-ar","44100","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(float)
S=[];E=[]
for v in m:      # first and last sample louder than 8 around the middle, no 5 ms of silence in between
    q=np.abs(v)>8; c=np.convolve(q,np.ones(221),"same")>0; mid=P+int(1.3*R)
    a=mid-(~c[:mid][::-1]).argmax(); b=mid+(~c[mid:]).argmax(); S.append(a+110); E.append(b-110)
S=np.array(S);E=np.array(E);n=E-S
u,k=np.unique(n//64*64,return_counts=True);print("length, samples (steps of 64) and count:",list(zip(u.tolist(),k.tolist())))
N=1<<21;X=np.fft.rfft(x,N);pos={}
for s in (36,45,51,52,95,26,71,48):
    t=m[s-1][P+int(.4*R):P+int(2.2*R)]-0;r=np.fft.irfft(X*np.conj(np.fft.rfft(t,N)),N)[:len(x)];pos[s]=int(r.argmax())-P-int(.4*R)
for a,b in ((36,45),(51,52),(95,26),(71,48)):
    print(a,b,"start to start",pos[b]+S[b-1]-pos[a]-S[a-1],"end of first to start of second, samples",pos[b]+S[b-1]-pos[a]-E[a-1])
    for s in (a,b):      # difference against 574016 near both ends, ms steps
        d=[];q=pos[s]
        for o in (S[s-1],E[s-1]-2400):
            i=np.arange(o,o+2400);l=q+i;ok=l>=0;w=np.where(ok,x[np.clip(l,0,len(x)-1)],0);y=m[s-1][i];d.append([round(float(np.abs(w-y)[k:k+200].mean()/(np.abs(w)[k:k+200].mean()+20)),2) for k in range(0,2400,200)])
        print("   ",s,"start",d[0],"end",d[1])
np.savez(sys.argv[1].replace("edges","ends"),S=S,E=E)
