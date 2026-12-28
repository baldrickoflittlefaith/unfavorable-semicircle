"""The eight units of 416: nets inside them, and which units are the same points.   nice PYTHON -B analysis/stem-ball/nets.py WORK > analysis/stem-ball/nets.txt"""
import sys; sys.path[:0]=["analysis/stem-ball","analysis/stem-blender"]; from joins import *; from data import *
W=sys.argv[1]; np.set_printoptions(linewidth=200,precision=2,suppress=True); c=corners(groups()); X=align([c[k*R+25727:k*R+25727+3328] for k in range(3)]); F=X.reshape(3,8,416,4,3); k=np.arange(416)
E=np.array([[gap(X,416*a+k,416*b+k,0,0).mean()+gap(X,416*a+k,416*b+k,2,2).mean() for b in range(8)] for a in range(8)])/2; print("true gap squared between units, same face and corner (levels squared); 0 = the same points"); print(E)
print("unit 4 less unit 3, by block of 32 faces (true distance, levels):",np.sqrt(np.array([gap(X,832+k[i:i+32],1248+k[i:i+32],0,0).mean() for i in range(0,416,32)])))
for n,Y in (("units 2, 3, 5",align(F[:,[1,2,4]].reshape(9,416,4,3))),("units 4, 6, 7",align(F[:,[3,5,6]].reshape(9,416,4,3))),("unit 1",F[:,0])):
    r=k%16; h=k[r%4!=3]; no=k[(r%4==3)&(k<415)]; v=k[r<12]; nv=k[(r>=12)&(k<412)]; m=lambda p,d,i,j: gap(Y,p,p+d,i,j).mean()
    L3=(m(h,1,3,0)+m(h,1,2,1)+m(v,4,1,0)+m(v,4,2,3))/(m(no,1,3,0)+m(no,1,2,1)+m(nv,4,1,0)+m(nv,4,2,3)); four=lambda st,i: np.mean([gap(Y,k[::4*st]+st*a,k[::4*st]+st*b,i,i).mean() for a in range(4) for b in range(a)])
    print(n,": joins of 4 x 4 nets / same pairs elsewhere",round(float(L3),2),"; four 2 x 2 nets round a point / round another corner",round(float(four(4,0)/four(4,1)),2),"; fours round a point",round(float(four(1,0)/four(1,1)),2))
