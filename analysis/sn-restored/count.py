"""Do the heights count? Reads the moving columns of the averaged sample, four values apart. python -B count.py"""
from values import *
def fir(y): return y
if __name__=="__main__":
    y=np.load(W/"sample.npy"); F=375.84; n=int(.89*F)
    A=read(y,FS,32*F,0,n*32,2300).reshape(n,32); s=A[int(.55*F):int(.69*F)].std(0)+A[int(.3*F):int(.5*F)].std(0); print("spread of the 32 places in the ramps",np.round(s/s.max(),2))
    ph=int(np.argmax(s[:16]+s[16:])); print("moving places:",ph,"and",ph+16,"of 32"); V=np.stack([A[:,ph],A[:,ph+16]],1); np.save(W/"cols.npy",V)
    for i in range(0,n,1):
        if i>85: print("%3d %.3f s %7.3f %7.3f"%(i,i/F,V[i,0]/abs(V).max(),V[i,1]/abs(V).max()),end="\n" if i%4==3 else " | ")
