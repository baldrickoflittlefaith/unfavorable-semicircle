"""Half A: share of grey pixels mixed, by squares; then what sets zones apart   -> zones.txt"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from decode import *
TP=np.rot90(P); g=A&(K>=0)&(cls(P)!=1)&(cls(TP)!=1)&(cls(TP)>=0)&(cls(P)!=cls(TP)); s=11
def grid(m,t):
    for i in range(0,n,s): print("  %3d "%i,*["%6s"%("%d/%d"%((m&t)[i:i+s,j:j+s].sum(),t[i:i+s,j:j+s].sum())) if t[i:i+s,j:j+s].any() else "     ." for j in range(0,n,s)])
print("grey, mixed / told, squares of 11 (rows down)"); grid(K>0,g)
print("coloured, turned grey"); c=A&(K>=0)&(cls(P)==1)&(cls(TP)!=1)&(cls(TP)>=0); grid(K>0,c)
print("share of white among grey pixels, in %, same squares; then share coloured")
for f,b in(((cls(P)==2),A&(cls(P)!=1)&(K>=0)),((cls(P)==1),A&(K>=0))):
    for i in range(0,n,s): print("  %3d "%i,*["%4d"%(100*(f&b)[i:i+s,j:j+s].sum()/max(1,b[i:i+s,j:j+s].sum())) for j in range(0,n,s)])
