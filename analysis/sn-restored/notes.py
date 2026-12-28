"""Step 3, first look: where the raster of 375.7 sounds, note by note, and its exact rate. python -B notes.py"""
from lib import *
def comb(y,F,n=4): t=np.arange(len(y))/FS; w=np.hanning(len(y)); return np.array([abs((y*w*np.exp(-2j*np.pi*F*m*t)).sum()) for m in range(1,n+1)])
if __name__=="__main__":
    T=int(.16*FS); 
    for k in EIGHT+[13,32,16]:
        R=np.load(W/f"rest-{k}.npy")
        for c in (0,1):
            x=R[c]; on=[]
            for a in range(0,len(x)-T,int(.04*FS)):
                y=x[a:a+T]; e=np.sqrt((y*y).sum()*(np.hanning(T)**2).sum())+1e-9; v=comb(y,375.7)/e; s=v[:4].min(); on.append(s)
            on=np.array(on); z=np.flatnonzero(on>.08); 
            if len(z):
                g=np.split(z,np.flatnonzero(np.diff(z)>3)+1); print(k,"LR"[c],"share of time %.3f"%(len(z)/len(on)),"runs",len(g)," ".join("%.2f-%.2f"%(q[0]*.04,q[-1]*.04+.16) for q in g)[:700],flush=True)
