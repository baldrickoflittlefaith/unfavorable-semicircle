"""Do the four-pointed shapes follow from VOX codes? See CHECKS.txt.   python shapes_vox.py > shapes_vox.txt
Run in the WORK folder of analysis/harvest-bytes (p.i16, num.npy, err.npy, adpcm.so), PYTHONPATH = analysis/harvest-bytes."""
import sys; from vox import *; from scipy.optimize import differential_evolution
W=220.5; T0=20700; N0=T0*625; NF=300*625                                    # as harvest-middle/shapes.py: 300 s from 5:45:00, one frame a value
P=np.array(P5[T0*5000:T0*5000+NF*8+16],float); V=P[:NF*8].reshape(-1,8); lv=np.clip(((V/128+128-5.5)/.96)[:,3:6].mean(1),0,255)
num=np.load("num.npy",mmap_mode="r"); X=np.array(num[N0:N0+NF],float); ok=np.repeat(np.load("err.npy")[T0:T0+300,0]<1.5,625)
OLD=np.array([33.65,6.485,2.945,2.22,137.156]); i0,r0=OLD[0],OLD[4]; H=30
FO=np.array([158,180,194,206,206,200,187,165,152,117,102,77,79,93,102,128.])  # both from harvest-middle/shapes.txt
def rows(k,r=r0,o=i0): return np.arange(int((r+k-H)*W),int((r+k+H)*W))       # frames of the piece k rows after the fitted one
def bright(i): u=(i-i0)%W; return (u>4)&(u<106)
cor=lambda a,b: float(np.corrcoef(a,b)[0,1])
def old(i,k,wrap=True): u=(i-i0)%W; d=(i-i0)/W-r0-k; s=(OLD[1]+OLD[2]*d**2*1e-3+OLD[3]*d**4*1e-6)*np.sin(np.pi*u/110.25); return FO[(s%1*16).astype(int)] if wrap else s
# 1 the tone in the numbers read
j=rows(0); g=ok[j]; print("fitted piece: %.0f%% of its frames readable"%(100*g.mean()))
def basis(i): a=2*np.pi*(i-i0)/W; return np.c_[[f(h*a) for h in range(1,6) for f in (np.sin,np.cos)]].T
C=[]
for c in (0,1):
    q,*_=np.linalg.lstsq(np.c_[basis(j)[g],np.ones(g.sum())],X[j[g],c],rcond=None); C.append(q[:10]); am=np.hypot(q[0:10:2],q[1:10:2]); print("channel %d: size of overtones 1 to 5: %s, offset %.0f, phase of the first %.2f rad"%(c+1,np.round(am).astype(int),q[10],np.arctan2(q[1],q[0])))
for d in (0,10,20,28):
    m=g&(abs(abs((j-i0)/W-r0)-d)<2.5)
    print("rows %2d from the middle: first overtone, top of a cycle: "%d,end=""); 
    for c in (0,1):
        if m.sum()<50: print("too few",end=" "); continue
        B=basis(j[m])[:,:2]; q,*_=np.linalg.lstsq(np.c_[B,np.ones(m.sum())],X[j[m],c],rcond=None); print("channel %d %.0f"%(c+1,np.hypot(*q[:2])),end="  ")
    print("| old formula x 256: %.0f, x 4,096: %.0f"%tuple((OLD[1]+OLD[2]*d**2*1e-3+OLD[3]*d**4*1e-6)*np.array([256,4096])))
# 2 the calculation
SH=[C[c]/np.hypot(C[c][0],C[c][1]) for c in (0,1)]                           # wave of each channel, first overtone = 1
def codes(i,k,p):    # p: a, b, c in 32,768ths; shift of the row in frames; level of channel 2 over channel 1
    d=(i-i0-p[3])/W-r0-k; l=(p[0]+p[1]*d**2*1e-3+p[2]*d**4*1e-6)*32768; B=basis(i-p[3]); n=np.stack([np.clip(np.round(l*(B@SH[0])),-32768,32767),np.clip(np.round(l*p[4]*(B@SH[1])),-32768,32767)],1).astype(int)&65535
    lo,hi=n&255,n>>8; return np.stack([lo>>4,lo&15,hi>>4,hi&15],2).reshape(-1,8)   # 8 codes a frame, from point 2
def play(c): w=decode(c.ravel()); return np.r_[w[-2:],w][:c.size].reshape(-1,8)      # back to frames that begin at point 0
val=lambda w: w[:,3:6].mean(1)
def sc(p,k,shift=0,w=None): i=rows(k); m=bright(i); return cor(val(play(codes(i,k+shift,p)) if w is None else w)[m],lv[i][m])
BO=[(.2,1.2),(-.5,.8),(-.8,.8),(-4,4),(.05,2.5)]
def fit(scale): R=differential_evolution(lambda p:-sc(np.r_[p[:3]/scale,p[3:]],0),BO,popsize=20,maxiter=80,seed=1,tol=1e-6); return np.r_[R.x[:3]/scale,R.x[3:]],-R.fun
if __name__=="__main__":
    p,f=fit(1); q,fq=fit(16); np.save("pvox.npy",p); np.save("pvox16.npy",q); print("VOX, fitted: %.3f"%f,np.round(p,4)); print("VOX, tone 16 times softer, fitted: %.3f"%fq,np.round(q,5))
    for k in (0,200,400,600):
        i=rows(k); m=bright(i); y=lv[i][m]; print("piece +%d: VOX %.3f | old formula %.3f | no restart %.3f | VOX moved by 7 rows %.3f %.3f | old moved %.3f | VOX, softer tone %.3f | measured against the fitted piece %.3f"%(k,sc(p,k),cor(old(i,k)[m],y),cor(old(i,k,False)[m],y),sc(p,k,7),sc(p,k,-7),cor(old(i,k+7)[m],y),sc(q,k),cor(y,lv[i-int(k*W)][m])))
    print("each point alone, whole rows, average of the three predicted pieces (points 0 to 7; codes: 2,3 low byte 1 | 4,5 high byte 1 | 6,7 low byte 2 | 0,1 high byte 2)")
    for nm,s in (("VOX",0),("moved by 7 rows",7)): print("  ",nm,np.round(np.mean([[cor(play(codes(rows(k),k+s,p))[:,a],V[rows(k),a]) for a in range(8)] for k in (200,400,600)],0),3))
    rng=np.random.default_rng(0); print("3 codes replaced by those of other frames, average of three pieces and 5 draws")
    for nm,L in (("none",[]),("low byte, upper half",[0]),("low byte, lower half",[1]),("whole low byte",[0,1]),("high byte, upper half",[2]),("high byte, lower half",[3]),("channel 2",[4,5,6,7])):
        r=[]
        for k in (200,400,600):
            for _ in range(5):
                c=codes(rows(k),k,p); 
                if L: c[:,L]=c[rng.permutation(len(c))][:,L]
                r.append(sc(p,k,w=play(c)))
        print("  %-22s %.3f"%(nm,np.mean(r)))
