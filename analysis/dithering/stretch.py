"HARVEST: is every 15th column a copy of the one before? By place in the period, over parts of the picture."
from neigh import *
A=H.astype(int);d=np.abs(A[:,1:]-A[:,:-1]).max(2);act=(np.maximum(A[:,1:],A[:,:-1]).max(2)>24)
def tab(n,y,x):
    dd,aa=d[y,x],act[y,x]; x0=x.start; c=(np.arange(dd.shape[1])+x0)%15
    print(n,"share of lit neighbours that are different (over 12 levels), by column number mod 15:"," ".join("%d:%.3f"%(i,(dd[:,c==i]>12)[aa[:,c==i]].mean()) for i in range(15)))
for n,y,x in (("top row",slice(0,1),slice(0,749)),("flag",slice(38,137),slice(36,162)),("top left",slice(138,320),slice(0,399)),("top right",slice(2,288),slice(402,749)),("text",slice(289,300),slice(405,749)),("bottom",slice(330,626),slice(0,675)),("bottom right",slice(330,626),slice(677,749)),("lowest band",slice(630,700),slice(0,749))): tab(n,y,x)
c7=np.arange(7,749,15);n=act[:,c7];print("pairs of columns 7 and 8 (mod 15): lit",n.sum(),"different by over 12 levels",(d[:,c7]>12)[n].sum(),"; over 30:",(d[:,c7]>30)[n].sum())
y,x=np.where((d[:,c7]>30)&n);print("where they differ: rows",np.unique(y)[:40],"cols",np.unique(c7[x]))
# rows the same way
e=np.abs(A[1:]-A[:-1]).max(2);ae=np.maximum(A[1:],A[:-1]).max(2)>24;r=np.array([(e[i]>12)[ae[i]].mean() if ae[i].sum()>50 else 1 for i in range(699)])
print("rows most like the next:",[(int(i),round(float(r[i]),3)) for i in np.argsort(r)[:14]])
D=np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGB")).astype(int);print("DEPTH picture",D.shape)
keep=np.arange(750)%15!=8;h=A[:,keep];print("HARVEST without the copies",h.shape,"same as DEPTH within 12:",(np.abs(h[:D.shape[0]]-D).max(2)<=12).mean())
