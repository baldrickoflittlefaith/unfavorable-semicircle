"""Reads the value at each tick of the clock.  python -B values.py WORK > values.txt   -> WORK/v.f4 (one value a tick, in units of 15,690), clock.json"""
import sys,json,numpy as np
W=sys.argv[1]+"/"; NAME=sys.argv[2] if len(sys.argv)>2 else "j"; X=np.memmap(W+NAME+".s16","i2","r"); R=44100; F=float(sys.argv[3]) if len(sys.argv)>3 else 933.57; N=len(X)
# phase of the clock in stretches of 20 s: how far the wave is from its resting heights, summed at 1 to 4 times the clock
def rest(a):
    x=X[a:a+20*R].astype(float); y=np.abs(x)/15690; d=np.minimum(np.abs(y-np.round(y)),.16); two=np.mean(np.abs(y-1)<.15)>.6
    return np.minimum(np.abs(y-1),.16) if two else np.minimum(np.abs(y-2*(y>1)),.16)
def fit(F):
    P=[]
    for a in range(0,N-20*R,20*R):
        s=rest(a); s=s-s.mean(); t=(a+np.arange(len(s)))/R; w=np.hanning(len(s)); z=np.array([(s*w*np.exp(-2j*np.pi*((k*F*t)%1))).sum() for k in (1,2,3)]); g=np.linspace(0,1,2000,endpoint=False); c=-sum((z[k-1]*np.exp(2j*np.pi*k*g)).real for k in (1,2,3)); i=int(c.argmax()); P.append((a/R+10,g[i],c[i]/w.sum()))      # g: tick phase in turns, t_tick=(n+g)/F
    return np.array(P)
P=fit(F); ph=np.unwrap(P[:,1]*2*np.pi)/2/np.pi
for _ in range(3):
    s=np.median((ph[40:]-ph[:-40])/(P[40:,0]-P[:-40,0])); F=F-s; P=fit(F); ph=np.unwrap(P[:,1]*2*np.pi)/2/np.pi
ok=np.abs(ph-np.median(ph))<.1; c=np.polyfit(P[ok,0],ph[ok],1,w=np.sqrt(P[ok,2].clip(0))); r=ph[ok]-np.polyval(c,P[ok,0]); F-=c[0]; ph0=c[1]
e=r.std()/np.sqrt(ok.sum())/P[ok,0].std()
print("clock %.7f +- %.7f ticks a second; first tick phase %.4f; %d of %d stretches in line, spread %.4f tick"%(F,e,ph0,ok.sum(),len(P),r.std())); print("44,100 / clock = %.7f   48,000 / clock = %.7f   22,050 / clock = %.7f   8,000 / clock = %.7f"%tuple(q/F for q in(44100,48000,22050,8000)))
n=int((N-1)/R*F-ph0); H=24; out=np.zeros(n,"f4"); win=lambda u:np.cos(np.pi*u/(2*H+2))**2
for a in range(0,n,200000):
    k=np.arange(a,min(n,a+200000)); p=(k+ph0)/F*R; b=np.floor(p).astype(int); s=np.zeros(len(k)); q=np.zeros(len(k))
    for j in range(-H+1,H+1):
        u=j-(p-b); w=np.sinc(u*.5)*.5*win(u); i=b+j; g=(i>=0)&(i<N); s[g]+=w[g]*X[i[g]]; q+=w
    out[a:a+len(k)]=s/q
out/=15690; out.tofile(W+NAME+"v.f4"); json.dump({"clock":F,"phase":ph0,"n":n},open(W+NAME+"clock.json","w"))
h=np.histogram(out,np.arange(-2.3,2.31,.2)); print("ticks",n,"\nheight, share %:"," ".join("%.1f:%.2f"%(a+.1,100*b/n) for a,b in zip(h[1],h[0]))); rr=np.round(out); print("within 0.15 of -2,-1,0,1,2: %.2f%%"%(100*np.mean(np.abs(out-rr)<.15)))
