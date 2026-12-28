#!/usr/bin/env python3
"""Final brightness curves of the handshake's tones, and pictures. python3 -I hs_picture.py 'file|channel|start|length' OUTPREFIX [DEC] [LOWEST_ROW] [TOP_ROW]
Rows f = 70.143*1.62713^k. Prints held-out error per set of rows, saves OUTPREFIX.npz / .txt / .png"""
from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,numpy as np; sys.path.insert(0,PROJECT + "/analysis/signals/part2"); from envelopes import *
from PIL import Image,ImageDraw
Q0,B0=1.62713,70.143
def phases(t,x,F,rounds=10,km=.012):
    n=len(F); s,p,K,_=solve(t,x,F,np.zeros(n),km,.1,quad=0,pos=False); c=s[:n]+1j*s[n:]; P=np.angle((c*abs(c)).sum(1))
    for i in range(rounds):
        s,p,K,_=solve(t,x,F,P,km,.1,quad=.05,pos=False); c=s[:n]+1j*s[n:]
        for j in range(n):
            if (c[j].real*abs(c[j])).sum()<0: P[j]+=np.pi; c[j]*=-1
        P=P+.8*np.angle((c*abs(c)).sum(1))
    return P%(2*np.pi)
def draw(T,A,F,out):
    n=len(F); W=1000; im=Image.new("RGB",(1100,n*30+40+5*(n*14+34)),"white"); d=ImageDraw.Draw(im); g=np.linspace(T[0],T[-1],W); M=np.array([np.interp(g,T,a) for a in A]); hi=np.percentile(M,98)
    im.paste(Image.fromarray((255*(1-np.clip(M[::-1]/hi,0,1))).astype(np.uint8)).resize((W,n*30),0),(90,14))
    for i,f in enumerate(F[::-1]): d.text((4,20+i*30),"%.1f Hz"%f,fill="black")
    for s in range(11): d.text((86+s*W/10,n*30+16),"%.2f"%(T[0]+(T[-1]-T[0])*s/10),fill="blue")
    y=n*30+40; a,b=.035,.985
    for N in(12,16,20,24,32):
        e=np.linspace(a,b,N+1); C=np.array([[np.interp(np.linspace(e[i],e[i+1],20),T,r).mean() for i in range(N)] for r in A]); u=(255*(1-np.clip(C[::-1]/hi,0,1))).astype(np.uint8); o=np.where(C[::-1]>.4*hi,0,255).astype(np.uint8)
        im.paste(Image.fromarray(u).resize((N*14,n*14),0),(90,y)); im.paste(Image.fromarray(o).resize((N*14,n*14),0),(110+32*14,y)); d.text((4,y),"%d columns"%N,fill="black"); y+=n*14+34
    im.save(out)
if __name__=="__main__":
    j,out=sys.argv[1:3]; dec=int(sys.argv[3]) if len(sys.argv)>3 else 16; lo=int(sys.argv[4]) if len(sys.argv)>4 else -5; hi=int(sys.argv[5]) if len(sys.argv)>5 else 5
    t,x=get(j,dec); F=B0*Q0**np.arange(float(lo),hi); P=phases(t,x,F); print("rows",F.round(1),"phases",np.degrees(P).round(),"held-out %.4f fitted %.4f"%held(t,x,F,P,.01,.05),flush=True)
    A,p,K,L=solve(t,x,F,P,.01,.05); T=np.arange(K)*.01; np.savez(out+".npz",F=F,P=P,T=T,A=A); 
    with open(out+".txt","w") as g:
        for f,a in list(zip(F,A))[::-1]: print("%6.1f"%f," ".join("%2d"%round(10*v) for v in a),file=g)
    draw(T,A,F,out+".png")
