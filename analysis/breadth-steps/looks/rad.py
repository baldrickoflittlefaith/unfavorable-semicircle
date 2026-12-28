import sys; A=sys.argv[1]; sys.argv=["",A+"/bp",A+"/bs"]; sys.path[:0]=["analysis/breadth-steps"]
from chain import *
x=np.load(BS+"/fine.npz")["x"]; C,cp,w=chain(x[0],shr=x[1],box=x[2:].reshape(-1,4)); m=common(F,C,len(C)-len(F),400); np.savez(BS+"/m.npz",m=m)
raw=np.linalg.norm(np.load(BS+"/old_cube.npz")["2.74v"],axis=1)[np.load(BS+"/start.npz")["ok"]]; print("raw cube radii",raw.min(),raw.max())
O=F[m[:,0]]; D=C[m[:,1]]; L=ALL[w[m[:,1]]]; sw=np.linalg.norm(O-D,axis=2).sum(1)>np.linalg.norm(O[:,::-1]-D,axis=2).sum(1); O=np.where(sw[:,None,None],O[:,::-1],O); c=(L%n); rc=np.linalg.norm(D,axis=2); ro=(O*D).sum(2)/rc
far=(c>=NC)&(rc>30); near=(c<NC); 
for nm,g in(("near big",near&(rc>14)),("near small",near&(rc<14)),("far big",far&(rc>60)),("far small",far&(rc<60))): print(nm,"calc",rc[g].mean().round(2),"measured along",np.median(ro[g]).round(3),ro[g].std().round(2),"corr with raw",np.corrcoef(ro[g],raw[c[g]%NC])[0,1].round(3))
g=(c>=NC)&(rc<9); print("small ball: calc vs measured",np.polyfit(rc[g],ro[g],1).round(3),"n",g.sum(),"corr",np.corrcoef(rc[g],ro[g])[0,1].round(3))
# per axis offset and scale of measured on calculated
for ax in range(3): print("axis",ax,np.polyfit(D[near][:,ax],O[near][:,ax],1).round(4),np.polyfit(D[far][:,ax],O[far][:,ax],1).round(4))
s=np.unique(c[g]-NC); print("small corners per corner: calc r mean, measured",[(int(i),round(rc[g&(c==i+NC)].mean(),1),round(ro[g&(c==i+NC)].mean(),1)) for i in s][:40])
