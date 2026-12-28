"""Marks in every set, broken lines included, and the picture shapes.png.   PY -B analysis/bar-digits/figure.py SOURCE WORK count > analysis/bar-digits/lengths.txt"""
import sys; sys.path.insert(0,"analysis/bar-digits"); from control import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
s=np.asarray(Y[:,37:50,:],np.float32)/64>60; w=lambda a:np.where(a.any((1,2)),50-np.argmax(a.any(1)[:,::-1],1),0); q=np.stack([w(s[:,r:r+2]) for r in(2,5,8)]+[w(s[:,11:13])],1); done=(q[:,3]==0); t=q[done].sum(1); two=done&(q[:,1]>0)
print("sets whose lines all end above the edge of the picture:",int(done.sum()),"of",len(q)); print("  together 19 to 21 pixels long:",int(((t>=19)&(t<=21)).sum())); a=q[two].sum(1); print("  of these with two or three lines:",int(two.sum()),"; together 19 to 21 pixels:",int(((a>=19)&(a<=21)).sum()),"; other lengths:",np.unique(a[(a<19)|(a>21)],return_counts=True)[0].tolist())
Z=np.load(W+"/real.npz"); L=library(); T,k=L["digits"]; S,C,p,_,_=score(T,Z["odd_R"]); i=int(S.argmin()); D=232-C[i]*(1-T[i][:,:4] if p[i] else T[i][:,:4]); R=Z["all_R"]; n=Z["all_n"]; o=np.argsort(-n)
plt.rcParams.update({"text.color":"#eee","font.size":12}); f,ax=plt.subplots(2,10,figsize=(12,4.2),facecolor="#0c0c0c")
for x in ax.ravel(): x.axis("off")
for j,u in enumerate(o): ax[0,j].imshow(R[u].reshape(2,2),cmap="gray",vmin=16,vmax=235); ax[0,j].set_title(f"{100*n[u]:.0f}%",fontsize=12)
for j in range(10): ax[1,j].imshow(D[j].reshape(2,2),cmap="gray",vmin=16,vmax=235); ax[1,j].set_title(str(j),fontsize=12)
f.text(.125,.95,"The seven shapes of ⊕BROTHER, 2 × 2 pixels each, and how common they are"); f.text(.125,.47,"The digits 0 to 9 in the typeface and size that come nearest"); f.subplots_adjust(top=.85,bottom=.02,hspace=.45); f.savefig("analysis/bar-digits/shapes.png",dpi=110,facecolor="#0c0c0c")
