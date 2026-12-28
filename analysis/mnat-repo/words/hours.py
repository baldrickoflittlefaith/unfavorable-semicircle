"""CLEAN 0, left channel at 5:58: the text at 200 characters a second, from the RAR copy, with only the line ends given.
Closed loop of 143 characters (five rounds, the middle four averaged). Tones above LIMIT of half the rate are missing in the sound
(it is fitted as such), so each character is found by least squares; line ends (13 10) stand where read before in the WebM copy.
Mark: "hours" holds if all five words round to it or are nearest to it among the listed rivals in at least four of five,
and the digits are given only where they miss a whole number by < 0.3. Use: python3 hours.py FILE SHIFT(seconds against the WebM copy)"""
import subprocess,sys,resource,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
f,sh=sys.argv[1],float(sys.argv[2]); A=356.0; D=220.5; N=143
PAT="x||x||||x||||x||xxxxxx||x||xx||x||xx||x||x||||x||xx||x||x||x||x||x||xx||x||x||xx||||xxxxx||||xxxxx||xxxxx||xxxxx||xxxxxx||x||x||x||x||xxx||xx||"
x=128+128*np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",f,"-ss",str(A),"-t","9","-vn","-ar","44100","-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)[:,0].astype(float)
hold={};i=0
while i<N:
    if PAT[i]=="|": hold[i]=13; hold[i+1]=10; i+=2
    else: i+=1
free=[i for i in range(N) if i not in hold]; q=np.zeros(N)
for i,t in hold.items(): q[i]=t
t0=(356.88551+sh-A+1)*44100; u=(np.arange(N*8)+.5)/8
R=np.array([np.interp(t0+(u+N*m)*D,np.arange(len(x)),x) for m in (1,2,3,4)]); y=R.mean(0); print("four rounds differ from their mean by %.2f"%(R-y).std())
def mat(p,K):
    k=np.arange(1,K+1); d=(u[:,None]-.5-p-np.arange(N)[None])/N; return (1+2*np.cos(2*np.pi*d[...,None]*k).sum(-1))/N
best=[]
for K in (66,67,68,69):
    for p in np.arange(-.1,.61,.02):
        M=mat(p,K); r=y-M@q; B=M[:,free]; low=y<1.2; use=~low
        for _ in range(8):   # the wave is cut off at the bottom of the scale (0): there it only has to lie at or under 0
            w=np.linalg.solve(B[use].T@B[use]+1e-5*np.eye(len(free)),B[use].T@r[use]); m=B@w-r; new=~low|(m>.3)
            if (new==use).all(): break
            use=new
        best.append((np.sqrt(np.mean(np.where(low,np.maximum(m,0),m)**2)),round(float(p),2),K,w))
best.sort(key=lambda z:z[0]); print('lowest value of the wave %.2f'%y.min()); print("best starts (miss, start, highest pitch):",[z[:3] for z in best[:4]],"| 0.1 away: %.2f"%min(z[0] for z in best if abs(z[1]-best[0][1])>.09))
v=q.copy(); v[free]=best[0][3]
W=["hours","gouts","fours","hotss","govts","hotts","tours","yours","pours","gourd","hound","house","iours"]
import itertools
for i in range(N):
    pass
o="";i=0; words=[]
while i<N:
    j=i
    while j<N and j not in hold: j+=1
    if j>i:
        z=v[i:j]; s="".join(chr(int(round(c))) if 32<=round(c)<127 else "?" for c in z); print("  %-7s"%s,z.round(2).tolist())
        if z[0]>90 and j-i>=5: words.append(z[:5])
    i=j+1 if j<N else N
    while i<N and i in hold: i+=1
print("off whole numbers, all free characters: %.3f (chance 0.289)"%np.sqrt(np.mean((v[free]-np.round(v[free]))**2)))
for z in words+[np.mean(words,0)]: print("  word",z.round(2).tolist(),sorted((round(float(np.sqrt(np.mean((z-[ord(c) for c in w])**2))),2),w) for w in W)[:4])
