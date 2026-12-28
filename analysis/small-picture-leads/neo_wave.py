"""Question 2: wave test of the leads.  python -B neo_wave.py WORK > neo_wave.txt"""
import sys,subprocess,numpy as np
from scipy.signal import fftconvolve,butter,sosfiltfilt
W=sys.argv[1]; SR=16000; z=np.load(W+"/hits.npz"); R,N,I,Q,S=z["res"],z["names"],z["info"],z["queries"],z["speeds"]; sp=S[I[:,1]]; cl=np.where(sp<.5,0,np.where(sp<=2,1,2)); plant=np.array([n[0].startswith("plant") for n in N]); neo=(I[:,0]<2)&(I[:,4]==0); up=(I[:,0]<2)&(I[:,4]==1)
def read(f,ss,t): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss","%.2f"%max(ss,0),"-t","%.2f"%t,"-i",f,"-map","0:a:0","-ac","2","-ar",str(SR),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32).reshape(-1,2)
X=read("analysis/unstretched/neo-restored-whole.mp3",0,40); hp=butter(4,150,"high",fs=SR,output="sos")
def match(p,y):
    p=p-p.mean(); n=len(p)
    if len(y)<=n or p.std()<1e-4: return 0.,0
    c=fftconvolve(y,p[::-1],"valid"); s=np.r_[0,np.cumsum(y.astype(float)**2)]; e=np.sqrt(np.maximum((s[n:]-s[:-n])*(p@p),1e-6)); c=c/e; k=int(np.abs(c).argmax()); return float(abs(c[k])),k
def test(j,i,at):
    q0,mode,back,ch=sp[i],I[i,2],I[i,3],I[i,0]; x=X[:,ch]; x=x[::-1] if back else x; f=N[j][4]; T0=max(at-4,0); y=read(f,T0,30.3*q0+8); out=[]
    for rev in (0,1):
        best=(0,0,0)
        for y1 in (y[:,0],y[:,1]):
            y1=sosfiltfilt(hp,y1)
            if mode==0:
                for q in q0*(1+np.arange(-.02,.0201,.0005 if q0<4 else .001)):
                    m=np.arange(int(2*SR*q))/q; h=[]
                    for a in np.linspace(1,27,8):
                        s=a*SR; p=np.interp(s+m,np.arange(len(x)),x); p=sosfiltfilt(hp,p); p=p[::-1] if rev else p; c0=int((at-T0+a*q)*SR); lo=max(0,c0-3*SR); v,k=match(p,y1[lo:c0+3*SR+len(p)]); h.append((v,(lo+k)/SR-a*q))
                    g=[b for v,b in h if v>=.5]; n=max([sum(abs(b-c)<.05*q for b in g) for c in g],default=0); best=max(best,(n,round(float(np.mean(sorted(v for v,_ in h)[-3:])),2),round(q,4)))
            else:
                h=[]
                for a in np.linspace(1,28,24): s=int(a*SR); p=sosfiltfilt(hp,x[s-800:s+3200].astype(float))[800:3200]; p=p[::-1] if rev else p; c0=int((at-T0+a*q0)*SR); lo=max(0,c0-SR); h.append(match(p,y1[lo:c0+SR+len(p)])[0])
                best=max(best,(sum(v>=.6 for v in h),round(float(np.median(h)),2),round(q0,4)))
        out.append(best)
    return out
def show(l,j,i,s): r=test(j,i,R[j,i,s+1]-(0 if s==0 else 0)); n=3 if I[i,2]==0 else 12; ok=r[0][0]>=n and r[1][0]<r[0][0]/2; print(l,"%.3f %s %.3f %s %s at %.1f s in %s | pieces, likeness, speed %s; reversed %s %s"%(R[j,i,s],Q[I[i,0]][0],sp[i],("tape","tempo")[I[i,2]],("forward","backward")[I[i,3]],R[j,i,s+1],N[j][4].split("/")[-1][:40],r[0],r[1],"FOUND" if ok else "no"),flush=True)
L=[]
for s in (0,2):
    for c in range(3):
        u=R[~plant][:,up&(cl==c),s].max(); T=np.where(neo&(cl==c))[0]
        for j in np.flatnonzero(~plant): i=T[R[j,T,s].argmax()]; L.append((R[j,i,s]/u,j,i,s))
L.sort(reverse=True); L=[l for l in L if l[0]>1]; print("leads above the upside-down copy: %d (by third or in line)"%len(L))
for _,j,i,s in L[:12]: show("lead",j,i,s)
P={l.split("\t")[0]:l.rstrip("\n").split("\t")[5].split() for l in open(W+"/plants.tsv")}
for j in np.flatnonzero(plant): w=P[N[j][0]]; T=np.where(neo&(abs(np.log(sp/float(w[0])))<.03)&(I[:,2]==(w[1]=="tempo"))&(I[:,3]==(w[2]=="backward")))[0]; show("planted "+" ".join(w[:4]),j,T[R[j,T,0].argmax()],0)
