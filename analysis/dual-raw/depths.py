# usage: python depths.py OUTDIR > depths.txt      CHECKS.txt, 4 and 5; xray-raw.png
import sys; sys.path.insert(0,"analysis/dual-raw")
from rawdual import *
from scipy import ndimage as nd
from scipy.spatial import cKDTree
T=cKDTree(U)
for R in (4,6): n=T.query_ball_point(U,R,return_length=True)-1; print("neighbours within %d levels: median %d, 1 in 100 has under %d | loose points (under 4): %.3f%% (%d)"%(R,np.median(n),np.percentile(n,1),100*(n<4).mean(),(n<4).sum()))
def solid(c):
    m=256//c+8; g=np.zeros((m,)*3,bool); q=U//c+4; g[q[:,0],q[:,1],q[:,2]]=1; g=nd.binary_closing(g,nd.generate_binary_structure(3,3),iterations=1); return g,nd.binary_fill_holes(g)
v={}
for c in (3,4,5):
    g,s=solid(c); v[c]=s.sum()*c**3; k=np.diff(np.pad(s,((0,0),(0,0),(1,1))).astype(int),axis=2); cnt=(k==1).sum(2); on=cnt>0
    print("cubes of %d: surface %d, filled %d, inside share %.2f, volume %d levels^3 | solid pieces met from front to back:"%(c,g.sum(),s.sum(),1-g.sum()/s.sum(),v[c]),{int(i):round(float((cnt[on]==i).mean()),2) for i in np.unique(cnt[on])})
print("volumes, against cubes of 3:",{c:round(v[c]/v[3],2) for c in v})
for w,gap in ((5,5),(6,12)):
    f=U[:,0]//w*60+U[:,1]//w; o=np.lexsort((U[:,2],f)); ff,z=f[o],U[o,2]; new=np.r_[True,np.diff(ff)>0]; j=np.r_[False,np.diff(z)>gap]&~new; lev=1+np.add.reduceat(j.astype(int),np.nonzero(new)[0]); print("separate depths in a %d x %d patch, gap over %d:"%(w,w,gap),{int(i):round(float((lev==i).mean()),2) for i in np.unique(lev)}," two or more: %.2f"%(lev>1).mean())
# front lumps, as in dual-layers/face.py
def first():
    t=np.full((256,256),999); np.minimum.at(t,(255-U[:,1],U[:,0]),U[:,2]); z=np.where(t<999,t,np.nan); full=z[tuple(nd.distance_transform_edt(np.isnan(z),return_distances=False,return_indices=True))]
    near=nd.binary_closing(np.pad(~np.isnan(z),6),iterations=3)[6:-6,6:-6]; m=nd.median_filter(nd.minimum_filter(np.where(near,full,999),3),5); return np.where(near,m,np.nan)
if __name__=="__main__":
    F=first(); print("front pieces (first surface under 26): middle depth at 1-3, 3-6, 6-10, 10+ from the edge")
    for lim in (26,20): 
        L,n=nd.label(F<lim)
        for i in range(1,n+1):
            m=L==i
            if m.sum()<100: continue
            d=nd.distance_transform_edt(m); print("  under %d: piece at red %.0f green %.0f, area %d:"%(lim,np.nonzero(m)[1].mean(),255-np.nonzero(m)[0].mean(),m.sum()),[round(float(np.median(F[m&(d>p)&(d<=q)])),1) for p,q in((0,3),(3,6),(6,10),(10,99)) if (m&(d>p)&(d<=q)).sum()>10])
    h=np.zeros((256,256)); np.add.at(h,(P[:,0],P[:,1]),1); h=nd.gaussian_filter(h,1.9)[2:246,10:254]; x=np.log1p(h/np.median(h[h>.05])); Image.fromarray((np.clip(np.rot90(x)/np.percentile(x,99.7),0,1)*255).astype("u1")).resize((1100,1100),1).save(sys.argv[1]+"/xray-raw.png")
