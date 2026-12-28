import sys; sys.path.insert(0,'./analysis/bring-place')
from tiles import *
z=9; r=RES(z); f=lambda lat,lon:(int((merc(lat,lon)[0]+np.pi*R)/r//256),int((np.pi*R-merc(lat,lon)[1])/r//256))
a,c=f(65,-120); b,d=f(50,-60); print(a,b,c,d,(b-a+1)*(d-c+1))
o=np.zeros(((d-c+1)*256,(b-a+1)*256),np.uint8)
for y in range(c,d+1):
    for x in range(a,b+1): o[(y-c)*256:(y-c+1)*256,(x-a)*256:(x-a+1)*256]=tile('s2cloudless-2020_3857',z,x,y).mean(2,dtype=np.float32)
np.savez(WORK+'/light_B.npz',a=o,x=a*256*r-np.pi*R,y=np.pi*R-c*256*r); print('done')
