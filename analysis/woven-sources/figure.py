"Side by side: the strip's first picture, DUAL there, and the colours the rule gives (each row by a rule fitted on the other half of the rows).   python -B analysis/woven-sources/figure.py PICS.npz"
from common import *
import sys
from sklearn.linear_model import LogisticRegression
from PIL import ImageDraw
Z=np.load(sys.argv[1]); D=Z["DUAL"].astype(float); v,m,y0,x0,_=parts(Z)["GOLDEN strip, first"]; h,wd=m.shape; C=np.array([(128,0,0),(128,0,128),(128,)*3,(128,128,0)]); lab=np.full(m.shape,-1)
for i,c in enumerate(C): lab[np.abs(v-c).max(2)<=1]=i
u=m&(lab>=0); u[762-y0:]=False; X=D[y0:]; blk=(np.arange(h)//8)%2==0; out=np.zeros((h,wd),int)
for s in (blk,~blk):
    g,b=[LogisticRegression(C=1e3,max_iter=3000).fit(X[u&s[:,None]]/64,np.isin(lab,k)[u&s[:,None]]).predict(X.reshape(-1,3)/64).reshape(h,wd) for k in ((2,3),(1,2))]; o=np.where(g,np.where(b,2,3),np.where(b,1,0)); out[~s]=o[~s]
# each place takes the colour of the nearest coloured dot of its row, so the bands can be seen
fill=np.zeros((h,wd),int)
for y in range(h):
    k=np.flatnonzero(m[y]&(lab[y]>=0)); fill[y]=lab[y][k[np.abs(np.arange(wd)[:,None]-k).argmin(1)]] if len(k) else -1
R=slice(1,762-y0); K=slice(390,765); bright=np.array([(200,30,30),(190,60,200),(190,190,190),(200,200,40),(0,0,0)])
P=[v[R,K]*(m[R,K][...,None])*1.6,D[y0:][R,K],bright[fill[R,K]],bright[out[R,K]]]; T_=["GOLDEN's strip, first picture (right half, brightened)","DUAL, the same rows and columns","GOLDEN's strip, gaps filled with the nearest dot's color in the row","The colors the rule makes from DUAL alone"]
f=3; hh=P[0].shape[0]*f; W=P[0].shape[1]*f; im=Image.new("RGB",(W,4*(hh+24)),"white"); d=ImageDraw.Draw(im)
for i,(p,t) in enumerate(zip(P,T_)): d.text((4,i*(hh+24)+6),t,fill="black"); im.paste(Image.fromarray(np.clip(p,0,255).astype(np.uint8)).resize((W,hh),Image.NEAREST),(0,i*(hh+24)+22))
im.save("analysis/woven-sources/fig-strip-is-dual.png"); print("rows",y0+1,"to 761; colours right on rows not used:",(out==lab)[u].mean().round(3))
