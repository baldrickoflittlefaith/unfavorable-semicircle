"The other operations.   python -B analysis/golden-stripes/ops.py PICS.npz"
from common import *
from itertools import permutations, product
from sklearn.tree import DecisionTreeClassifier
rng=np.random.default_rng(1); main=(Y<364)[:,None]&(lab>0); C=COL.astype(float)
def near(o): return ((o[...,None,:]-C[1:])**2).sum(-1).argmin(-1)+1
eps=1e-6
MODE={"subtract":lambda x,f:x-f,"add":lambda x,f:x+f,"difference":lambda x,f:abs(x-f),"multiply":lambda x,f:x*f/255,"screen":lambda x,f:255-(255-x)*(255-f)/255,"overlay/hard light":lambda x,f:np.where(x<128,2*x*f/255,255-2*(255-x)*(255-f)/255),
 "burn":lambda x,f:255-(255-x)*255/(f+eps),"dodge":lambda x,f:x*255/(255-f+eps),"linear light (add, minus 255, doubled)":lambda x,f:x+2*f-255,"hard mix":lambda x,f:np.where(x+f>=255,255.,0)}
flat=np.array(list(product([0,32,64,96,128,160,192,224,255],repeat=3)),float); perm=list(permutations(range(3))); ns=len(flat)*6*len(MODE)
def search(M,tr,te):
    t=np.flatnonzero((main&tr[:,None]).ravel()); t=rng.choice(t,1500,False); X=M.reshape(-1,3)[t]; l=lab.ravel()[t]; best=(-1,)
    for m,f in MODE.items():
        for p in perm:
            for i in range(0,len(flat),81):
                o=np.clip(f(X[None][...,p],flat[i:i+81,None]),0,255).astype(np.float32); a=(near(o)==l).mean(1); j=a.argmax()
                if a[j]>best[0]: best=(a[j],m,p,flat[i+j])
    _,m,p,fl=best; u=main&te[:,None]; return best,(near(np.clip(MODE[m](M[u][:,p],fl),0,255))==lab[u]).mean()
M=D[Y][:,1152-XS]; sp=blk; te=main&~sp[:,None]; tr=main&sp[:,None]; print("scores: share of lit test places given the right one of the four colours. Test rows: blocks of 8. Commonest colour of the training rows: %.3f"%(lab[te]==np.bincount(lab[tr]).argmax()).mean())
print("a rounding each channel to n levels, then the nearest stripe colour:",[(n,round((near(np.round(M[te]/255*(n-1))/(n-1)*255)==lab[te]).mean(),3)) for n in range(2,10)],"| best of 6 channel orders and 8 level counts %.3f"%max((near(np.round(M[te][:,p]/255*(n-1))/(n-1)*255)==lab[te]).mean() for n in range(2,10) for p in perm))
b=(-1,)
for t in product(range(16,136,8),range(152,240,8),range(48,128,8)):
    k=(M>=np.array(t))@np.array([4,2,1]); tab=np.array([np.bincount(lab[tr&(k==i)],minlength=5).argmax() if (tr&(k==i)).any() else 1 for i in range(8)]); a=(tab[k[tr]]==lab[tr]).mean()
    if a>b[0]: b=(a,t,(tab[k[te]]==lab[te]).mean(),tab)
print("b one threshold per channel, best colour handed to each of the 8 classes: thresholds",b[1],"test %.3f (1,650 settings)"%b[2])
print("c nearest stripe colour, no change: %.3f; best order of channels %.3f"%((near(M[te])==lab[te]).mean(),max((near(M[te][:,p])==lab[te]).mean() for p in perm)))
r=search(M,sp,~sp); print("d,e blends with one flat colour (%d settings): best"%ns,r[0],"test %.3f"%r[1],flush=True)
z=[search(D[Y+d][:,1152-XS],sp,~sp)[1] for d in np.linspace(-160,390,12).astype(int)]; print("   the same search on 12 slides: best %.3f, middle %.3f"%(max(z),np.median(z)))
Rm=np.repeat(D[Y].mean(1)[:,None],len(XS),1)
for n,X in (("DUAL's pixel",M),("row average",Rm)):
    F=feats(X); print("h free lookup (tree) on",n,[(d,round(DecisionTreeClassifier(max_depth=d,min_samples_leaf=20).fit(F[tr],lab[tr]).score(F[te],lab[te]),3)) for d in (3,5,8)])
# g: the colour mix whose average is the row's colour
from scipy.optimize import nnls
mix=[]
for i in np.flatnonzero(lit&(Y<364)&~sp):
    w=nnls(np.r_[C.T,1e3*np.ones((1,5))],np.r_[D[Y[i]].mean(0),1e3])[0]; o=np.bincount(lab[i][lab[i]>=0],minlength=5)/(lab[i]>=0).sum(); mix.append(.5*abs(w-o).sum())
print("g dither of the row average with the five colours: MIX distance, middle row %.3f (mark 0.10)"%np.median(mix))
