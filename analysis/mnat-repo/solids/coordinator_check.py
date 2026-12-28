"""Separate check of two results; run from the project folder.
1. FOND: do the directions of neighbouring colours agree at the third-fourth and sixth-first of every six, as corners 1 2 3 3 4 1 would?
2. SLIM 1 and 3 against HARVEST: one 20-second piece of SLIM's left side is looked for in a whole hour of HARVEST by cross-correlation."""
import numpy as np, subprocess
import sys; sys.path.insert(0,"analysis/mnat-repo/solids")
from fond_load import colours; c=colours(); print("pixels",len(c))
ok=(c>=12).all(1); u=c/np.maximum(np.linalg.norm(c,axis=1,keepdims=True),1)
def ang(a,b): k=ok[a]&ok[b]; return np.degrees(np.arccos(np.clip((u[a[k]]*u[b[k]]).sum(1),-1,1))).mean()
n=len(c)//6*6; i=np.arange(0,n,6)
print("step from place to place in a group of six:",[round(ang(i+k,i+k+1),2) for k in range(5)],"| first to sixth %.2f"%ang(i,i+5))
for s in (1,2,4): j=np.arange(s,n-6,6); print("  groups begun",s,"later: third-fourth %.2f, first-sixth %.2f"%(ang(j+2,j+3),ang(j,j+5)))
def snd(p,a,d,r=8000):
    x=subprocess.run(["ffmpeg","-v","error","-nostdin","-ss",str(a),"-t",str(d),"-i",p,"-af","pan=mono|c0=c0,aresample=%d"%r,"-f","f32le","-"],stdout=subprocess.PIPE).stdout; return np.frombuffer(x,np.float32).astype(float)
H="one-offs/second-channel/♐HARVEST-Zi0Xvn2AeFc.webm"; A="archive-org/unfavorablesemicircle_201912/youtube2/"
h=snd(H,22800,3000); r=8000
def find(q):
    q=q-q.mean(); N=1<<int(np.ceil(np.log2(len(h)+len(q)))); x=np.fft.irfft(np.fft.rfft(h,N)*np.conj(np.fft.rfft(q,N)),N)[:len(h)-len(q)]
    C=np.r_[0,np.cumsum(h)]; D=np.r_[0,np.cumsum(h*h)]; L=len(q); m=(C[L:]-C[:-L])[:len(x)]/L; v=(D[L:]-D[:-L])[:len(x)]/L-m*m
    z=x/np.sqrt(np.maximum(v,1e-12)*L*(q@q)); k=int(np.abs(z).argmax()); w=np.abs(z).copy(); w[max(0,k-800):k+800]=0; return k/r+22800,z[k],w.max()
for nm in ("♐SLIM 1-7aTUD2s0lDA.webm","♐SLIM 3-DezMGw0g5W0.webm","♐SLIM 0-TZzDa-e1nJs.webm"):
    for t in (400,500,570,650): 
        k,z,w=find(snd(A+nm,t,20)); print(nm[1:7],"piece from %d s: best at %.2f s of HARVEST (difference %.3f), likeness %.3f, next %.3f"%(t,k,k-t,z,w))
