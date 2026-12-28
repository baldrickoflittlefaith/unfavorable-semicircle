"""Step 3, one more way: loudness of 24 bands, foretold from the damaged bands around it in time and pitch by a linear rule. Learnt from known damaged pieces of ALL kinds (speech, music, machines ...), so that it does not lean to speech.
PY -B analysis/rapid-voice/gains.py WORK > analysis/rapid-voice/gains.txt    learns from half of the training sources, judges on the other half; then learns from the whole training half: WORK/gains.npz"""
import sys,numpy as np; from scipy.signal import stft,istft; sys.path.insert(0,"analysis/rapid-voice"); import undo as U
SR=44100; N=1764; H=441; q=np.fft.rfftfreq(N,1/SR); ED=np.geomspace(100,5500,25); M=np.array([np.interp(np.log(np.maximum(q,1)),np.log([ED[max(i-1,0)]*.98 if i else 60,np.sqrt(ED[i]*ED[i+1]),ED[min(i+2,24)]]),[0,1,0]) for i in range(24)]); M/=M.sum(1,keepdims=True)+1e-9
Z=lambda x:stft(x,SR,nperseg=N,noverlap=N-H)[2]
def logb(z): return np.log(M@np.abs(z)**2+1e-9)
CT=(-9,-6,-4,-2,-1,0,1,2,4,6,9)
def design(B):
    n=B.shape[1]; P=np.pad(np.pad(B,((0,0),(9,9)),"edge"),((2,2),(0,0)),"edge"); return lambda b:np.concatenate([P[b+2+k,9+c:9+c+n][None] for k in (-2,-1,0,1,2) for c in CT]+[np.ones((1,n))])
def fit(names,W):
    A=[np.zeros((56,56)) for _ in range(24)]; R=[np.zeros(56) for _ in range(24)]
    for n in names:
        B=logb(Z(U.a_cut(np.load(f"{W}/d/{n}.npy").astype(float)))); C=logb(Z(np.load(f"{W}/k/{n}.npy").astype(float))); m=min(B.shape[1],C.shape[1]); B=B[:,:m]-B.mean(1,keepdims=True); C=C[:,:m]; C=np.maximum(C,C.max(1,keepdims=True)-9); C=C-C.mean(1,keepdims=True); D=design(B)
        for b in range(24): X=D(b)[:,::3]; A[b]+=X@X.T; R[b]+=X@C[b,::3]
    return np.array([np.linalg.solve(a+np.eye(56)*a.trace()/56*.003,r) for a,r in zip(A,R)])
def apply(x,K):
    y=U.a_cut(x); z=Z(y); B=logb(z); m=B.mean(1,keepdims=True); D=design(B-m); t=np.array([K[b]@D(b) for b in range(24)]); g=np.clip(t-(B-m),-8,3)/2; c=np.sqrt(ED[1:]*ED[:-1]); G=np.array([np.interp(np.log(np.maximum(q,1)),np.log(c),g[:,i]) for i in range(g.shape[1])]).T; o=istft(z*np.exp(G),SR,nperseg=N,noverlap=N-H)[1]; return np.pad(o,(0,max(0,len(x)-len(o))))[:len(x)]
if __name__=="__main__":
    W=sys.argv[1]; T=[l.split("\t") for l in open(W+"/list.tsv")]; T=[r for r in T if r[2]=="train"]; second=lambda n:any(s in n for s in ("cawein","mckinney","weeds","katydid","m7","r1-","r12","r16","retio","engineA-1","engineA-3","drumA-1","drumA-3","tuneA-1","clips"))
    K=fit([r[0] for r in T if not second(r[0])],W); a=[];b=[];o1=[];o2=[]
    for r in T:
        if second(r[0]):
            x=np.load(f"{W}/d/{r[0]}.npy").astype(float); c=np.load(f"{W}/k/{r[0]}.npy").astype(float); p,s=U.likeness(U.a_cut(x),c),U.likeness(apply(x,K),c); (a if r[1] in("reading","list","computer voice") else o1).append(p); (b if r[1] in("reading","list","computer voice") else o2).append(s)
    print(f"speech, {len(a)} pieces from other readers than those learnt from: before {np.mean(a):.3f}, after {np.mean(b):.3f}, better in {np.mean(np.array(b)>a):.2f}\nother sounds, {len(o1)}: before {np.mean(o1):.3f}, after {np.mean(o2):.3f}")
    np.savez(W+"/gains.npz",K=fit([r[0] for r in T],W)); print("learnt from all",len(T),"training pieces")
