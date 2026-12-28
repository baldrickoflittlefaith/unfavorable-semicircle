"""python3 -B colours.py REAL.npz SIM.npz ... : how the dots' colours were drawn, real against SIMULATED rules"""
import sys,numpy as np; from dots import *
def get(f):
    Y,U,V=load(f); v,q,d,b=find(Y); y=d+b[v]; r,c=q//50,q%50; u0=np.median(U.reshape(len(U),-1),1); v0=np.median(V.reshape(len(V),-1),1)
    strong=(b[v]<=90)&(y>=110); edge=((r==49)|(c==49))&(b[v]<=90)&(abs(d)>30); ins=(r<48)&(c<48)&strong
    cu=U[v,r//2,c//2]-u0[v]; cv=V[v,r//2,c//2]-v0[v]
    return dict(y=y[strong],b=b[v][strong],lighter=np.mean(d>0),eu=cu[edge],ev=cv[edge],ey=y[edge],iu=cu[ins],iv=cv[ins])
def ks(a,b):
    x=np.sort(np.concatenate([a,b])); return abs(np.searchsorted(np.sort(a),x,'right')/len(a)-np.searchsorted(np.sort(b),x,'right')/len(b)).max()
def line(n,g): 
    p=np.polyfit(g['b'],g['y'],1); print(f"{n:26s} strong {len(g['y'])} lighter {g['lighter']*100:.1f}%  Y 5/25/50/75/95/99.9/max: {' '.join('%.0f'%x for x in np.percentile(g['y'],[5,25,50,75,95,99.9,100]))}  slope on background {p[0]:+.3f} +- {np.sqrt(g['y'].var()/g['b'].var()/len(g['y'])):.3f}, over 160 {np.mean(g['y']>160)*100:.1f}%  edge dots {len(g['eu'])}, spread of U {g['eu'].std():.1f} V {g['ev'].std():.1f}; inside U {g['iu'].std():.2f} V {g['iv'].std():.2f}, no colour left {np.mean((abs(g['iu'])<.5)&(abs(g['iv'])<.5))*100:.0f}%")
R=get(sys.argv[1]); line('REAL',R)
b=R['b']; e=np.percentile(b,[0,20,40,60,80,100])
print('  REAL, background fifths: mean Y',' '.join('%.0f-%.0f: %.1f (%.1f%% over 160)'%(lo,hi,R['y'][k].mean(),100*np.mean(R['y'][k]>160)) for lo,hi in zip(e,e[1:]) if (k:=(b>=lo)&(b<=hi)).any()))
for f in sys.argv[2:]:
    g=get(f); line('SIMULATED '+f.split('/')[-1][4:-4],g); print('    gap to the real ones: Y %.4f  edge U %.4f  edge V %.4f'%(ks(R['y'],g['y']),ks(R['eu'],g['eu']),ks(R['ev'],g['ev'])),' (luck, 5 in 100: %.4f, %.4f)'%(1.36*(1/len(g['y'])+1/len(R['y']))**.5,1.36*(1/len(g['eu'])+1/len(R['eu']))**.5))
