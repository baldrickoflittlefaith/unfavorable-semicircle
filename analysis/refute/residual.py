import subprocess,glob,numpy as np
from PIL import Image
V=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",glob.glob("one-offs/first-channel/*LOCK-P5V*.mkv")[0],"-an","-fps_mode","passthrough","-pix_fmt","rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE).stdout,np.uint8).reshape(-1,2500,3)
V=np.stack([np.median(f,0) for f in V])
k=(38*np.arange(len(V))+11)//30; seen=np.zeros(62500,bool); seen[k]=True; seen=seen.reshape(250,250); r=lambda a,b:np.corrcoef(a,b)[0,1]
def run(name,C):
    X=np.zeros((62500,3)); X[k]=V; D=np.zeros((62500,3)); D[k]=C.reshape(-1,3)[k]-V
    lit=(X.max(1)>20)&seen.ravel(); u,g=np.unique(X[lit].astype(int),axis=0,return_inverse=True); g=g.ravel(); n=np.bincount(g); print(name,'lit seen pixels',lit.sum(),'different video colours',len(u),'pixels whose colour occurs 2 or more times',(n[g]>1).sum())
    E=D.copy(); m=np.stack([np.bincount(g,D[lit][:,i])/n for i in range(3)],1); E[lit]=D[lit]-m[g]; one=np.zeros(62500,bool); one[lit]=n[g]>1
    def turn(D,use):
        o=[]
        for a,b in ((0,1),(1,2)):
            f=(D[:,a]-D[:,b]).reshape(250,250); L=use.reshape(250,250); q,Q=np.rot90(f),np.rot90(L); v=r(f[L&Q],q[L&Q]); w=[]
            for i in range(-12,13):
                for j in range(-12,13):
                    if abs(i)+abs(j)>1: M=L&np.roll(Q,(i,j),(0,1)); w.append(r(f[M],np.roll(q,(i,j),(0,1))[M]))
            o.append(f"{v:+.3f} ({v/np.std(w):+.1f} spreads, highest other {max(w):.3f}, n {(L&Q).sum()})")
        return ' | '.join(o)
    print('  remainder as it is            ',turn(D,lit)); print('  less the mean of its colour   ',turn(E,one))
    rng=np.random.default_rng(1); z=[]
    for t in range(200):
        o=np.lexsort((rng.random(len(g)),g)); p=np.lexsort((rng.random(len(g)),g)); d=D[lit].copy(); d[o]=D[lit][p]; S=D.copy(); S[lit]=d
        z.append([r((S[:,a]-S[:,b]).reshape(250,250)[M],np.rot90((S[:,a]-S[:,b]).reshape(250,250))[M]) for a,b in ((0,1),(1,2)) for M in [lit.reshape(250,250)&np.rot90(lit.reshape(250,250))]])
    z=np.array(z); print('  exchanged within a colour: mean',z.mean(0).round(3),'highest of 200',z.max(0).round(3))
P=lambda p:np.asarray(Image.open(p).convert("RGB")).astype(float)
run('copy of 2022',P("sources/community-wiki/docs/june_22_LOCK_version.png"))
F=P("analysis/forgery-test/OUR-FAKE-lock-better-not-original.png"); F=F[F.shape[0]-750:,(F.shape[1]-750)//2:][:750,:750][1::3,1::3]; run("project's imitation",F)
