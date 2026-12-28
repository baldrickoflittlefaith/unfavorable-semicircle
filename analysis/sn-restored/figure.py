"""Figure: the averaged sample as rows of 8 values beside the list in ⊕BELT 0, and its moving numbers. python -B figure.py"""
from values import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, re
y=np.load(W/"sample2.npy"); F=375.84; n=334; A=read(y,FS,32*F,0,n*32,2300).reshape(n,32); a=np.load(W/"cols.npy"); x=decode(path("BE0"))[0][int(277.5*SR):int(280*SR)].astype(float); R=9127.7/8; m=300; B=read(x,SR,32*R,.8,m*32,9000).reshape(m,32)
v=np.array([[float(q) for q in w.split("/")] for l in open(H_/"belt0_rows.txt") if re.match(r" *\d+ 278",l) for w in l.split()[2:]])[:m]
fig,ax=plt.subplots(2,2,figsize=(15,7.6),gridspec_kw=dict(height_ratios=(1,1.5))); T=("⊕BROTHER 5 and 4, right side: average of 58 repeats, filter undone","⊕BELT 0, left side, 278.30 to 278.56 s, as posted")
for j,(im,h) in enumerate(((A,a/abs(a).max()),(B,v))):
    ax[0,j].imshow(im.T/np.percentile(abs(im),99.5),aspect="auto",cmap="gray",vmin=-1,vmax=1,extent=[0,len(im),8,0]); ax[0,j].set_title(T[j],fontsize=11); ax[0,j].set_ylabel("place in the row of 8 values"); g=.97 if j==0 else .63
    ax[1,j].plot(h[:,0]*127/g,".",ms=5,color="#1f5fa8",label="first number of the row"); ax[1,j].plot(h[:,1]*127/g,".",ms=5,color="#d9822b",label="second number, four values later"); ax[1,j].axhline(127,color="#999",lw=.7); ax[1,j].axhline(-128,color="#999",lw=.7); ax[1,j].set_xlim(0,len(im)); ax[1,j].set_ylim(-175,175); ax[1,j].set_xlabel("row"); ax[1,j].set_ylabel("height, if the jump is one turn of a byte"); ax[1,j].legend(fontsize=8,loc="lower left")
plt.tight_layout(); plt.savefig(H_/"rows.png",dpi=110)
