"""Whole picture: the copy taken away, what changes, and the drawings   -> unmix.txt, bring-unmixed.png, bring-unmixed-smooth.png"""
import sys; sys.path[:0]=["analysis/bring-unmixed"]
from method import *; from undoA import less; from PIL import Image; from scipy.ndimage import gaussian_filter as G
P=lay(np.clip(rgb(),0,255)); n=147; k=np.isfinite(P[...,0]); k[73,73]=False
def like(u,v): m=np.isfinite(u)&np.isfinite(v); return np.corrcoef(u[m],v[m])[0,1]
def away(t):
    _,j=explained(P[k],np.rot90(P,t)[k],.81,.41); Q=P.copy(); v=Q[k]; v[j>=0]=COR[j[j>=0]]; Q[k]=v; F=np.full((n,n),-1); F[k]=j; return Q,F
mid=((P[k]>30)&(P[k]<225)).any(1); Q,F=away(1); H,FH=away(2); m=F>=0
print("shown pixels",k.sum(),"with a middle step",mid.sum(),"explained and put back",m.sum(),"(%.1f%% of all)"%(100*m.sum()/k.sum()),"of them grey P",np.isin(F[m],(0,7)).sum(),"coloured P",(~np.isin(F[m],(0,7))).sum())
S=step(P); S[P<34]=0; S[P>221]=5; C=np.rot90(S); left=k&~m&((P>30)&(P<225)).any(2); dark=left&(P.max(2)<85)&(C==5).all(2); print("middle steps left",left.sum(),"of them dark tints on a white turned pixel",dark.sum())
yy,xx=np.mgrid[:n,:n]; X,D=P[k],np.rot90(P)[k]; blk=((yy>=16)&(yy<=93)&(xx>=55)&(xx<=133)|(yy>=62)&(yy<=92)&(xx<55))[k]; wh=lambda v:v.min(1)>221; bl=lambda v:v.max(1)<34; g=lambda v,c:(abs(v-c)<20).all(1)
for nm,z in (("white block and band",blk),("rest",~blk)):
    a=(z&bl(X)&wh(D)).sum(); b=(z&g(X,48)&wh(D)).sum(); c=(z&wh(X)&bl(D)).sum(); d=(z&g(X,207)&bl(D)).sum(); print(nm,"| black on white: plain",a,"mixed",b,"| white on black: plain",c,"mixed",d)
    print("     coloured P with a grey turned pixel: mixed",int((z&~np.isin(F[k],(-1,0,7))&(wh(D)|bl(D))).sum()),"plain",int((z&(((X<34)|(X>221)).all(1))&~wh(X)&~bl(X)&(wh(D)|bl(D))).sum()))
gm=m&np.isin(F,(0,7)); print("weights measured: dark on white %.3f, white on black %.3f"%(np.mean(X[g(X,48)&wh(D)])/np.mean(D[g(X,48)&wh(D)]),1-np.mean(X[g(X,207)&bl(D)])/252))
nb=[((0,2),(2,0)),((1,1),(1,-1))]
for nm,A in (("as it is",P),("copy taken away",Q),("taken away at the half turn (wrong on purpose)",H)):
    b=A.max(2); z=less(b); print("%-46s"%nm,"turn 1 %.3f, half %.3f"%(like(z,np.rot90(z)),like(z,np.rot90(z,2))),"| neighbours: diagonal %.3f, two apart %.3f"%tuple(np.mean([like(b,np.roll(b,d,(0,1))) for d in e]) for e in nb[::-1]),"| on changed pixels only: diagonal %.3f"%np.mean([like(np.where(m,A.max(2),np.nan),np.roll(b,d,(0,1))) for d in ((1,1),(1,-1),(-1,1),(-1,-1))]))
def fill(A,s=0):
    ok=np.isfinite(A[...,0]).astype(float); f=np.nan_to_num(A)
    if s: return np.stack([G(f[...,i],s) for i in range(3)],-1)/np.maximum(G(ok,s),1e-6)[...,None]
    o=np.zeros_like(f); w=np.zeros((n,n)); 
    for d in ((0,1),(0,-1),(1,0),(-1,0)):
        kk=np.zeros((n+2,n+2)); ff=np.zeros((n+2,n+2,3)); kk[1:-1,1:-1]=ok; ff[1:-1,1:-1]=f; o+=np.roll(ff,d,(0,1))[1:-1,1:-1]; w+=np.roll(kk,d,(0,1))[1:-1,1:-1]
    return np.where(ok[...,None]>0,f,o/np.maximum(w,1)[...,None])
B=np.where(m[...,None],np.rot90(P),np.nan)     # the second layer where it can be seen
im=lambda v,z=6: np.asarray(Image.fromarray(np.clip(v,0,255).round().astype(np.uint8)).resize((n*z,n*z),0)); gap=np.full((n*6,18,3),128,np.uint8); row=lambda L:np.concatenate(sum([[im(v),gap] for v in L],[])[:-1],1)
Image.fromarray(row([fill(P),fill(Q)])).save("analysis/bring-unmixed/bring-unmixed.png"); Image.fromarray(row([fill(P,1.2),fill(Q,1.2)])).save("analysis/bring-unmixed/bring-unmixed-smooth.png")
Image.fromarray(row([fill(Q),np.where(m[...,None],np.nan_to_num(B),128)])).save("analysis/bring-unmixed/bring-layers.png")
