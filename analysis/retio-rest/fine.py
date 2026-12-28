"""fine.py HERE HERE SOUND.npy RECORD Q LONG T0 T1 STRETCHES LENGTHS : the same, any grid (replaced by saws.py)"""
import sys; sys.path.insert(0,sys.argv[1]); from scanp import *
exec(open(sys.argv[2]+"/scanl.py").read().split("b=read")[0].split("import *",1)[1])
b=read(sys.argv[4]); a=np.load(sys.argv[3]).astype(float); b=shift(b,3810.67,0,len(a)); q=float(sys.argv[5]); L=float(sys.argv[6]); t0,t1=float(sys.argv[7]),float(sys.argv[8]); dls=eval(sys.argv[9]); Ps=eval(sys.argv[10])
t,C=cmap(a,b,q,L,t0,t1); g=np.isfinite(C[:,0]); t,C=t[g],C[g]; V=np.array([(ex(t,C,q,L,P,-d),L+d,P) for d in dls for P in Ps]); z=(V[:,0]-np.median(V[:,0]))/(1.48*np.median(abs(V[:,0]-np.median(V[:,0])))); o=np.argsort(-z)[:12]; print(q,t0,t1,len(V),[(round(float(V[i,1]),5),round(float(V[i,2]),2),round(float(z[i]),1)) for i in o])
