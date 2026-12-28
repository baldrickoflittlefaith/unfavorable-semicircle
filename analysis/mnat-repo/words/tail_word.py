"""CLEAN, right channel, 997.6 to 998.03 s: a pure tone of 83.33 Hz about a mean of 72, with nothing at 166.7 or 250 Hz.
A loop of k characters at R a second has only tones at R/k, 2R/k ... under R/2. One tone alone at 83.33 Hz therefore
means three characters at 250 a second (or two at 166.67, whose one tone lies on the limit and would be weakened).
Three characters follow completely from mean, height and phase. The phase comes from the end of the main text
(grid of 147 samples, start S0) and, separately, from the point where silence begins. No word is supplied.
Use: python3 tail_word.py FILE S0 [seconds from, to]"""
import subprocess,sys,resource,itertools,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
p,S0=sys.argv[1],float(sys.argv[2]); A=996.0
x=128+128*np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",p,"-ss",str(A),"-t","3","-vn","-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)[:,1].astype(float)
o=A*44100; t=np.arange(len(x))+o
a,b=(float(sys.argv[3]),float(sys.argv[4])) if len(sys.argv)>4 else (997.68,997.96)
m=(t>=a*44100)&(t<b*44100)
def fit(P):
    M=np.c_[np.ones(m.sum()),np.cos(2*np.pi*t[m]/P),np.sin(2*np.pi*t[m]/P)]; c,_,_,_=np.linalg.lstsq(M,x[m],rcond=None); return c,(x[m]-M@c).std()
Ps=np.arange(526,533,.02); r=[fit(P)[1] for P in Ps]; P0=Ps[int(np.argmin(r))]; c,sd=fit(529.2)
H=np.hypot(c[1],c[2]); print("period by fit %.2f samples (three characters at 250 a second: 529.2); left over %.3f"%(P0,sd)); print("mean %.3f, height %.3f"%(c[0],H))
val=lambda T:c[0]+c[1]*np.cos(2*np.pi*T/529.2)+c[2]*np.sin(2*np.pi*T/529.2)
# main text: known loop on the grid; its last character
W="stabilitory...hold..."
# where does the wave leave the main text? compare the pair sums on the grid with the loop continued
n0=int((997.3*44100-S0)/147); g=S0+147*np.arange(n0,n0+140); g=g[g<t[-1]-2]; v=np.interp(g,t,x); d=v[:-1]+v[1:]
s=np.array([ord(z) for z in W],float); s2=s+np.roll(s,-1); k=np.arange(len(d))
ro=min(range(21),key=lambda q:np.abs(d[:60]-s2[(k[:60]+q)%21]).mean()); ms=np.abs(d-s2[(k+ro)%21]); i=int(np.flatnonzero(ms>6)[0])
print("main text runs to the character",W[(i+ro)%21],"at %.1f (%.4f s); next grid place %.1f"%(g[i],g[i]/44100,g[i+1]),"text before it:","".join(W[(j+ro)%21] for j in range(i-20,i+1)))
start=g[i]+147/2  # edge between the last character and the next one
e=t[np.flatnonzero(np.abs(x-128)>28)[-1]]; e2=np.flatnonzero(np.abs(x-128)>3)[-1]+o
print("the wave is half way to silence at %.1f; loop lasts %.2f characters of 176.4 samples"%(e,(e-start)/176.4))
for name,edge in (("first characters, from the end of the main text",start+88.2),("last characters, back from silence",e-88.2)):
    z=val(edge+176.4*np.arange(3)*(1 if 'first' in name else -1)); z=z if 'first' in name else z[::-1]
    print("  %-48s"%name,z.round(2),"".join(chr(int(round(q))) for q in z),"rms from whole numbers %.3f"%np.sqrt(np.mean((z-z.round())**2)))
# all strings of three printable characters by mean and height only (any phase)
R=[]
for q in itertools.product(range(32,127),repeat=3):
    if q[0]!=min(q): continue
    f=(q[0]+q[1]*np.exp(-2j*np.pi/3)+q[2]*np.exp(-4j*np.pi/3))*2/3; R.append((np.hypot(sum(q)/3-c[0],abs(f)-H),"".join(map(chr,q))))
R.sort(); print("three characters by mean and height only, turning allowed (miss, string):",[(round(float(a),3),b) for a,b in R[:14]])
print("  of capitals only:",[(round(float(a),3),b) for a,b in R if b.isupper() and b.isalpha()][:8])
