"JALVINSACH and the grid: which places are used. Also exactness of the grid: is any grid place in HARVEST's or GOLDEN's top part ever the same picture?"
from neigh import *
a=J[4:].max(2)
for n,q in (("dim (41 to 170)",(a>40)&(a<=170)),("bright (over 200)",a>200)):
    print("JALVINSACH",n,"share by even/odd row %.3f %.3f"%(q[::2].mean(),q[1::2].mean()),"by column mod 12",np.round([q[:,i::12].mean() for i in range(12)],3),"by row mod 12",np.round([q[i::12].mean() for i in range(12)],3))
b=J[4:]; q=(a>200)
u=np.where((a[:,:]>200).mean(0)>3*np.median((a>200).mean(0)))[0]; print("columns with over 3 times the usual bright dots:",u.tolist(),"steps",np.diff(u).tolist())
u=np.where((a>200).mean(1)>2*np.median((a>200).mean(1)))[0]+4; print("rows with over 2 times:",u.tolist())
# flat stripe rows in GOLDEN top right: only the grid places are lit
g=G[172:376,386:560].max(2)>24; print("GOLDEN top right, rows 172 to 375, columns 386 to 559, share lit by (row, column) even/odd:",[[round(float(g[i::2,j::2].mean()),4) for j in (0,1)] for i in (0,1)])
# HARVEST: dark side of the first picture where only the grid is lit
h=H7[200:320,0:60].max(2)>40; print("HARVEST lower left corner, copies out, same table:",[[round(float(h[i::2,j::2].mean()),4) for j in (0,1)] for i in (0,1)])
h=H[200:320,0:60].max(2)>40; print("the same before the copies were taken out:",[[round(float(h[i::2,j::2].mean()),4) for j in (0,1)] for i in (0,1)])
