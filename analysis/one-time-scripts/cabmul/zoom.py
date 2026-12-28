import numpy as np,sys
from PIL import Image
S=sys.argv[1];g=np.load(S+"/mulrgb.npy").astype(int);z=np.load(S+"/meta.npz");miss=np.ones(4096,bool);miss[z["mn"]]=0;miss=miss.reshape(64,64)
pal={".":(253,155,0),"L":(0,98,254),"D":(0,10,255),"G":(0,88,0)}
for r in range(18,60):
    print("%2d "%r,end="")
    for c in range(20,46):
        p=g[r,c]; s="?" if miss[r,c] else None
        if s is None:
            q=min(pal,key=lambda k:np.abs(p-pal[k]).max()); e=np.abs(p-pal[q]).max(); s=q if e<=6 else (q.lower() if e<=45 and q!="." else ("," if q=="." and e<=45 else " "))
        print(s,end=" ")
    print()
for r in(28,29,30,31,51,52,56,38,40,43): print(r,[tuple(g[r,c].tolist()) for c in range(29,40)])
Image.fromarray(np.kron(g[14:62,18:52].astype(np.uint8),np.ones((24,24,1),np.uint8))).save(S+"/zoom.png")
