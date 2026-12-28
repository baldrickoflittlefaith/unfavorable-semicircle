"T12. Run from the project folder."
import numpy as np,subprocess,glob
f=[g for g in glob.glob("archive-org/first-channel-clips/original/*61460*")][0]
r=[np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-map","0:a:0","-af","pan=mono|c0=c%d"%c,"-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32) for c in(0,1)]
n=min(map(len,r));X=np.stack(r)[:,:n];print("stereo samples",n);S=X[:,3409:58705]
def ac(p):return [round(float(np.corrcoef(c[:-p],c[p:])[0,1]),3) for c in S]
print("repeat after 383, 384, 385 samples:",ac(383),ac(384),ac(385))
def score(Z,p):  # mean cycle of the first half against the second half
    a,b=Z[:,:27648],Z[:,27648:];f=lambda q:np.stack([q[:,i::p].mean(1) for i in range(p)],1);u,v=f(a),f(b);return float(np.corrcoef((u-u.mean(1,keepdims=True)).ravel(),(v-v.mean(1,keepdims=True)).ravel())[0,1])
P=[8,12,16,24,32,48,64,96,128,192,384]+[31,33,30,34,36,28,40];print("mean cycle, first half against second:",{p:round(score(S,p),2) for p in P})
W=S.reshape(2,144,384);rng=np.random.default_rng(1);C=[]
for _ in range(1000):
    q=rng.permutation(384);C.append(score(W[:,:,q].reshape(2,-1),32))
D=[]
for _ in range(1000):D.append(score(np.concatenate([np.roll(W[:,:,32*k:32*k+32],int(rng.integers(32)),2) for k in range(12)],2).reshape(2,-1),32))
m=np.stack([S[:,i::32].mean(1) for i in range(32)],1);sp=np.abs(np.fft.rfft(m-m.mean(1,keepdims=True),axis=1))**2
print("32: %.3f; columns exchanged, highest of 1000 %.3f (middle %.3f); groups of 32 turned %.3f (middle %.3f)"%(score(S,32),max(C),np.median(C),max(D),np.median(D)))
print("mean cycle against itself half a cycle later:",[round(float(np.corrcoef(c,np.roll(c,16))[0,1]),2) for c in m],"left against right %.2f"%np.corrcoef(*m)[0,1],"share of odd overtones",[round(float(s[1::2].sum()/s.sum()),2) for s in sp],"share of all power %.3f"%(m.var(1).sum()/S.var(1).sum()))
def cov(Z,p):
    a,b=Z[:,:27648],Z[:,27648:];f=lambda q:np.stack([q[:,i::p].mean(1) for i in range(p)],1);u,v=f(a),f(b);return float(((u-u.mean(1,keepdims=True))*(v-v.mean(1,keepdims=True))).mean(1).sum()/Z.var(1).sum())
V={p:cov(S,p) for p in range(5,401)};o=sorted(V,key=V.get)[::-1];print("T12b strength in % of the power:",[(p,round(100*V[p],2)) for p in o[:14]]);nm=[p for p in o if p%32];print("  best lengths that are no multiple of 32:",[(p,round(100*V[p],2)) for p in nm[:6]])
C=[];D=[]
for _ in range(1000):
    C.append(cov(W[:,:,rng.permutation(384)].reshape(2,-1),32));D.append(cov(np.concatenate([np.roll(W[:,:,32*k:32*k+32],int(rng.integers(32)),2) for k in range(12)],2).reshape(2,-1),32))
print("  32: %.2f; columns exchanged at most %.2f; groups of 32 turned at most %.2f, middle %.2f"%(100*V[32],100*max(C),100*max(D),100*np.median(D)))
