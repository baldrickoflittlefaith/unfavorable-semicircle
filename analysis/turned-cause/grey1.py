"""Half A: when C is coloured and its place shows black or white, which?   -> grey1.txt"""
import sys; sys.path[:0]=["analysis/turned-cause"]
from decode import *
nm=["black","blue","green","cyan","red","magenta","yellow","white"]; TP,TK=np.rot90(P),np.rot90(K); m=A&(K>0)&(TK>=0); c,t=code(C),code(TP)
for lbl,z in(("all",m),("C on own kind 1",m&(K==1)),("C on own kind 2",m&(K==2))):
    print(lbl,"C (rows) by colour now at the place (columns)",nm); T=np.array([[(z&(c==i)&(t==j)).sum() for j in range(8)] for i in range(8)])
    for i in range(8): print("  %-8s"%nm[i],T[i])
print("own colour P of plain, kind 1, kind 2 pixels in A, outside block/band; inside")
for z in(~BLK,BLK): print(np.array([[(A&z&(K==k)&(code(P)==i)).sum() for i in range(8)] for k in range(3)]))
print("mixed-in colour C of kind 1, 2:"); print(np.array([[(A&(K==k)&(c==i)).sum() for i in range(8)] for k in(1,2)]))
print("P (rows) by C (columns), kinds together, outside turned block"); print(np.array([[(A&(K>0)&(code(P)==i)&(c==j)).sum() for j in range(8)] for i in range(8)]))
print("plain pixels P (rows) by colour at turned place"); print(np.array([[(A&(K==0)&(code(P)==i)&(t==j)).sum() for j in range(8)] for i in range(8)]))
