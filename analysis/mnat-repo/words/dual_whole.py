"""DUAL, the whole track: (1) the block made again from the text, for each possible number of turns of the fast sentence;
(2) every held letter of the track in order, to see where the blocks are cut and whether any other letter stands anywhere.
Use: python3 dual_whole.py FILE"""
import subprocess,sys,resource,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
c=56.6926; un=.00265; R=1000
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-nostdin","-i",sys.argv[1],"-vn","-af","pan=mono|c0=c0","-ar",str(R),"-f","f32le","-"],stdout=subprocess.PIPE).stdout,"<f4").astype(float)
w=np.hanning(52)[1:-1]; w/=w.sum(); x=np.convolve(x,w,"same")/un+128
# (2) held letters
sd=np.array([x[i:i+300].std() for i in range(0,len(x)-300,50)]); f=sd<.35; e=np.flatnonzero(np.diff(np.r_[0,f.astype(int),0])).reshape(-1,2)
H=[]
for a,b in e:
    if b-a<6: continue
    m=np.median(x[a*50+50:b*50+200]); 
    if H and abs(H[-1][2]-m)<.35 and a*.05-H[-1][1]<.3: H[-1][1]=b*.05+.3; continue
    H.append([a*.05,b*.05+.3,m])
line="";t0=H[0][0];last=None
for a,b,m in H:
    if last is not None and a-last>1.5: print("  %7.1f s  %s"%(t0,line)); line="";t0=a
    line+= "_" if abs(m-128)<1 else chr(int(round(m))) if abs(m-round(m))<.3 else "(%.1f)"%m
    last=b
print("  %7.1f s  %s"%(t0,line))
# (1) the block, averaged over 14 rounds, from the start of the fast part
per=2919*c; L=[31,35,33,34,35,35,38,38,29,40,27,35,39,35,40]; W="THEREISALWAYSMORE"; S="THERE IS ALWAYS MORE "
# edge between the held T and H in the first block
q=[h for h in H if abs(h[2]-84)<.4][0]; r=np.arange(int(q[1]*R)-600,int(q[1]*R)+900); y=x[r]-78; g=np.flatnonzero((y[:-1]>0)&(y[1:]<=0)); TH=r[g[-1]]
A=np.mean([x[int(TH+k*per)-int(2500*c):int(TH+k*per)+int(600*c)] for k in range(1,14)],0); D=c/8; n=int(len(A)/D)
idx=(np.arange(n)*D).astype(int); y=A[idx]-128; ks=(2500*c)/D # place of the edge T|H
print("block made again from the text (rms miss in steps, largest miss, what stands between the last space and the first held T, turns, characters of the first T, of the last E):")
m=np.arange(n); sel=np.arange(60,n-60); tp=np.arange(-40,41,2); allr=[]
def fit(X,ranges=(110,111,112)):
    best=(9e9,)
    for turns in ranges:
        for L1 in range(24,42):
            L17=2919-21*turns-sum(L)-L1-len(X)
            if L17<1: continue
            s=np.array([ord(z) for z in S*turns]+list(X)+[ord(z) for z in W[0]*L1+"".join(a*k for a,k in zip(W[1:16],L))+W[16]*L17],float)-128
            v=s[np.floor((m+.5-ks)/8+21*turns+len(X)+L1).astype(int)%2919]; M=np.stack([v[sel-k] for k in tp],1); h=np.linalg.solve(M.T@M+1e-6*np.eye(len(tp)),M.T@y[sel]); d=y[sel]-M@h
            best=min(best,(np.sqrt((d**2).mean()),np.abs(d).max(),turns,L1,L17))
    return best
for name,X in (("nothing",[]),("13 10",[13,10]),("10 13",[10,13]),("10",[10]),("13",[13]),("0",[0]),("0 0",[0,0]),("10 10",[10,10]),("13 13",[13,13]),("9",[9]),("9 9",[9,9]),("32 32",[32,32]),("32 13 10",[32,13,10]),("13 10 13 10",[13,10,13,10]),("13 10 10",[13,10,10]),("0 0 0",[0,0,0]),("46 46",[46,46])): r=fit(X,(110,111,112) if X in ([],[13,10]) else (111,)); allr.append((r[0],name)); print("  %-12s %.3f %.1f  %s"%(name,r[0],r[1],r[2:]))
g=[(fit([a,b],(111,))[0],a,b) for a in range(0,33,4) for b in range(0,33,4)]; g.sort(); print("two characters, each from 0 to 32 in steps of 4, best:",[(round(z[0],3),z[1],z[2]) for z in g[:6]])
print("spread of the wave itself: %.2f"%y.std())
