"""Tests R1 and R3 of CHECKS.txt: a constant distance at some lag? do sides this small survive the video? After test.py.   nice PYTHON -B analysis/stem-ball/layers.py WORK > analysis/stem-ball/layers.txt"""
import sys; sys.path[:0]=["analysis/stem-ball","analysis/stem-blender"]; from joins import *; from shapes import *; from data import *
W=sys.argv[1]; c_=corners(groups()); st=lambda a,n: align([c_[k*R+a:k*R+a+n] for k in range(3)]); RR=st(29055,19984); np.save(W+"/rest.npy",RR); np.set_printoptions(linewidth=200,precision=2,suppress=True)
def r1(X,nm,w=64):
    m=X.mean(2); n=m.shape[1]; o=[]
    for l in range(64,n*2//3):
        g=m[:,l:]-m[:,:-l]; t=((g.sum(0)**2).sum(1)-(g**2).sum((0,2)))/6; k=len(t)//w; q=t[:k*w].reshape(k,w).mean(1); o.append(q.std()/q.mean())
    o=np.array(o); i=np.argsort(o)[:6]; print(nm,"middle",np.median(o).round(2),"lowest",[(int(a)+64,round(float(o[a]),2)) for a in i])
r1(np.load(W+"/ball8.npy"),"eight units"); r1(RR[:,160:],"19,824 small faces"); r1(st(2183,9042),"lump")
A=rounds()[:3]
for a in (21375,7,11225):
    X=view(A,a,1024); Q=subdivide(*PLANE,5); f,d=turn(X.mean((0,2)),Q.mean(1)); k=np.arange(1024); Mside=[((Q[:,(i+1)%4]-Q[:,i])**2).sum(1).mean()*d["k"]**2 for i in range(4)]; print("disc at",a,"true side^2",np.array(Mside),"measured",np.array([gap(X,k,k,i,(i+1)%4).mean() for i in range(4)]),"small ones only, joined corners 4-1, 3-2 of next in a row (true 0):",np.array([gap(X,k[k%16<15],k[k%16<15]+1,i,j).mean() for i,j in ((3,0),(2,1))]))
