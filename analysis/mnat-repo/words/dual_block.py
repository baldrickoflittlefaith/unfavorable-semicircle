"""DUAL: what does the repeating block of the sound consist of? Every part is written out in characters.
1. period of the block and of the fast loop; 2. the held letters: level and length of each in characters;
3. how many turns of the fast loop; 4. the whole block is made again from that text and compared with the wave, second by second.
Mark: a place where something else stands shows as a second in which the made wave misses by more than twice the usual amount.
Use: python3 dual_block.py FILE"""
import subprocess,sys,resource,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
R=1000; x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",sys.argv[1],"-vn","-af","pan=mono|c0=c0","-ar",str(R),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").astype(float)
w=np.hanning(52)[1:-1]; w/=w.sum(); x=np.convolve(x,w,"same"); print("length %.1f s"%(len(x)/R))
# quiet parts
sd=np.array([x[i:i+100].std() for i in range(0,len(x)-100,100)]); ms=np.array([np.median(sd[max(0,i-5):i+5]) for i in range(len(sd))]); q=ms<.008
def runs(f):
    e=np.flatnonzero(np.diff(np.r_[0,f.astype(int),0])).reshape(-1,2); return e
Q=[(a/10,b/10) for a,b in runs(q) if b-a>50]; print("quiet parts (s):"," ".join("%.1f-%.1f"%z for z in Q))
g=np.diff([a for a,b in Q]); rough=np.median(g[(g>100)&(g<250)]); s0=int((Q[0][1]-0)*R) # block counted from the end of the first quiet part
L=int(rough*R); seg=x[s0:s0+L]
def like(a,b): return np.corrcoef(a,b)[0,1]
far=8; best=max((like(seg,x[s0+far*L+d:s0+far*L+d+L]),far*L+d) for d in range(-3000,3001) if s0+far*L+d+L<len(x)); per=best[1]/far; print("block %.3f s (likeness to the 8th later one %.5f)"%(per/R,best[0]))
n=0; A=np.zeros(int(per)); 
for k in range(0,20):
    a=int(round(s0+k*per)); b=x[a:a+int(per)]
    if len(b)<int(per) or like(b,seg[:len(b)])<.98: break
    A+=b; n+=1
A/=n; print("rounds averaged:",n)
# fast loop
lo=A[5000:100000]-A[5000:100000].mean(); F=np.fft.rfft(lo,1<<21); ac=np.fft.irfft(np.abs(F)**2); i=900+int(np.argmax(ac[900:1500]));
def fold(p,y,t): 
    b=((t/p)%1*210).astype(int); s=np.bincount(b,y,210)/np.bincount(b,minlength=210); return ((y-s[b])**2).mean(),s
t=np.arange(5000,100000); p=min((fold(p,A[t],t)[0],p) for p in np.arange(i-2,i+2,.005))[1]; print("fast loop %.3f ms; character %.4f ms; block %.3f characters"%(p,p/21,per/(p/21)))
c=p/21
# mean height of every character of the block; the unit is the one of own_check.py (found without letters)
un=.00265; N=int(round(per/c)); v=np.array([A[int(round(k*c)):int(round((k+1)*c))].mean()/un+128 for k in range(N)])
off=min(range(21),key=lambda o:0) # places are counted from the block's start
M=v[:21*105].reshape(105,21); m=np.median(M,0); d=np.abs(M-m).max(1); print("fast part: the same 21 values in all of the first 105 turns: largest departure of any character %.2f steps, median %.2f"%(d[2:].max(),np.median(np.abs(M-m))))
last=max(k for k in range(21*100,N) if abs(v[k]-m[k%21])<1.5 and all(abs(v[j]-m[j%21])<1.5 for j in range(k-10,k))); print("fast part ends after character %d (%.2f turns)"%(last+1,(last+1)/21))
# held part: level runs, edge where the wave passes half way
z=v[last+1:]; k0=last+1; P=[]; k=0
while k<len(z)-3:
    j=k
    while j+1<len(z) and abs(z[j+1]-z[j])<.35: j+=1
    if j-k>=8: P.append([k0+k,k0+j,float(np.median(z[k:j+1]))])
    k=j+1
J=[P[0]]
for q in P[1:]:
    if abs(q[2]-J[-1][2])<.45: J[-1][1]=q[1]; J[-1][2]=(J[-1][2]+q[2])/2
    else: J.append(q)
E=[]
for a,b in zip(J[:-1],J[1:]):
    h=(a[2]+b[2])/2*un+0-128*un; r=np.arange(int((a[1]-1)*c),int((b[0]+2)*c)); y=A[r]-h; g=np.flatnonzero(y[:-1]*y[1:]<=0); E.append((r[g[0]]+y[g[0]]/(y[g[0]]-y[g[0]+1]))/c)
E=np.array(E); print("held levels: %d"%len(J)); print("  read:","".join(chr(int(round(q[2]))) for q in J),"heights",[round(q[2],2) for q in J])
print("  each lasts, in characters:",np.diff(E).round(2),"(first and last not measured here)")
# anything else?
left=[]
for q in range(k0,N):
    inside=any(a+2<=q<=b-2 for a,b,_ in J); 
    if not inside: left.append(q)
print("characters of the held part that lie within 2 of a change of level or outside a level:",len(left),"of",N-k0)
dev=max(np.abs(v[a+3:b-2]-l).max() for a,b,l in J); print("largest departure inside a held level: %.2f steps"%dev)
