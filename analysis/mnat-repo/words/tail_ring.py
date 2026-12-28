"""What rate has the last loop? Near its two ends the wave rings at just under half its rate (250 a second: 119 to 125 Hz;
333 a second: 158 to 167; 500 a second: 237 to 250). The steady tone, fitted in the middle, is subtracted, and the
strongest pitch of the remainder is measured. The main text (300 a second, 142.86 Hz) and the join list/main text are the check.
Use: python3 tail_ring.py FILE EDGE"""
import subprocess,sys,numpy as np
p,edge=sys.argv[1],float(sys.argv[2]); A=996.0
x=128+128*np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",p,"-ss",str(A),"-t","3","-vn","-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)[:,1].astype(float)
o=A*44100; end=edge+105*176.4; t=np.arange(len(x))+o
def basis(T): return np.c_[np.ones(len(T)),np.cos(2*np.pi*T/529.2),np.sin(2*np.pi*T/529.2)]
m=(t>997.72*44100)&(t<997.92*44100); c=np.linalg.lstsq(basis(t[m]),x[m],rcond=None)[0]; r=x-basis(t)@c
print("steady part: values at 176.4 from the edge, moved by 0:",(basis(edge+88.2+176.4*np.arange(3))@c).round(2),"left over",r[m].std().round(3))
for nm,a,b in (("just after the main text",edge+200,edge+200+3000),("just before silence",end-3200,end-200)):
    q=r[int(a-o):int(b-o)]; T=np.arange(len(q))/44100; w=np.hanning(len(q)); f=np.arange(40,400,1.); G=np.abs(np.exp(-2j*np.pi*f[:,None]*T)@(q*w))/w.sum()*2
    pk=sorted([(round(float(G[i]),2),int(f[i])) for i in range(1,len(G)-1) if G[i]>G[i-1] and G[i]>G[i+1]],reverse=True)[:5]; print(nm,"(height, Hz):",pk)
s=[(k,x[int(k-o)].round(1)) for k in np.arange(end-1000,end+900,44.1)]
print("wave every ms around the end:",[v for _,v in s]); print("wave every ms around the start of the loop:",[x[int(k-o)].round(1) for k in np.arange(edge-1000,edge+1800,44.1)])
print("first sample of exact silence after the loop: %.1f characters of 176.4 after the edge"%((t[np.flatnonzero(np.abs(x-128)>.6)[-1]]-edge)/176.4))
