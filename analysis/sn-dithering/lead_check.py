# Written separately: in plain 10 x 10 squares of BROTHER's hidden picture, do "red is half" and "blue is 0" go together (+1) or avoid each other (-1)?
# python -B analysis/sn-dithering/lead_check.py > analysis/sn-dithering/lead_check.txt (from the project folder)
import sys; sys.path.insert(0,"analysis/sn-dithering")
import numpy as np
from load import get
G=get("BROTHER"); A=G["red"]<G["red"].max()*.6; B=G["b0"]
def table(A,B):
    o=np.full((10,10),np.nan)
    for i in range(10):
        for j in range(10):
            a,c=A[i*10:i*10+10,j*10:j*10+10].ravel(),B[i*10:i*10+10,j*10:j*10+10].ravel()
            if .15<a.mean()<.85 and .15<c.mean()<.85: o[i,j]=np.corrcoef(a,c)[0,1]
    return o
T=table(A,B); print("squares, top to bottom ( . = too few dots)")
for q in T: print(" ".join("   . " if np.isnan(v) else "%+.2f"%v for v in q))
print("squares over +0.8:",(T>.8).sum()," under -0.8:",(T<-.8).sum())
m=[np.nanmax(abs(table(A,np.roll(B,(dy,dx),(0,1))))) for dy in range(0,100,13) for dx in range(0,100,13) if (dy,dx)!=(0,0)]; print("blue slid %d ways: strongest square anywhere %.2f"%(len(m),max(m)))
