"BROTHER: size of the repeated square, where opposite edges join, and which of the two places has the broken edge. Run from the project folder."
import numpy as np, resource
from PIL import Image, ImageDraw
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
I=np.asarray(Image.open("analysis/brother-texture/brother-exact.png").convert("RGB")).astype(int)
if I.shape[0]==1024: I=I[::2,::2]
lit=I.max(2)>60;J=np.roll(I,(-256,-256),(0,1));l2=np.roll(lit,(-256,-256),(0,1))
a=lit&l2&(((I>128)==(J>128)).all(2));b=lit|l2
y,x=np.mgrid[:512,:512]
def dist(cy,cx): return np.abs(y-cy)+np.abs(x-cx)
def gain(cy,cx,r):
    m=dist(cy,cx)<=r;M=m|np.roll(m,(256,256),(0,1));return a[M].sum()/b[M].sum()-a[~M].sum()/b[~M].sum(),a[M].sum(),b[M].sum()
best=max(((a[m].sum()-.12*b[m].sum()),cy,cx,r) for cy in range(246,267,2) for cx in range(246,267,2) for r in range(120,180,2) for m in [dist(cy,cx)<=r])
best=max(((a[m].sum()-.12*b[m].sum()),cy,cx,r) for cy in range(best[1]-2,best[1]+3) for cx in range(best[2]-2,best[2]+3) for r in range(best[3]-3,best[3]+4) for m in [dist(cy,cx)<=r])
_,cy,cx,r=best;d=dist(cy,cx);print("centre row %d column %d, half diagonal %d, side %.0f pixels"%(cy,cx,r,r*2**.5))
dc=np.minimum(np.abs(y-cy),512-np.abs(y-cy))
for lo in range(r-60,r+61,10):
    m=(d>lo)&(d<=lo+10);print("  distance %3d to %3d: equal %.3f of lit"%(lo,lo+10,a[m].sum()/b[m].sum()))
m=d<=r;out=(d>r+3)&(np.roll(d,(256,256),(0,1))>r+3)
print("inside: %d of %d lit places equal (%.3f); outside both squares %d of %d (%.3f)"%(a[m].sum(),b[m].sum(),a[m].mean()/b[m].mean(),a[out].sum(),b[out].sum(),a[out].sum()/b[out].sum()))
g=np.log1p(I.sum(2));c=lambda u,v:np.corrcoef(u,v)[0,1]
print("opposite edges, by stretch of 64 pixels (0 = corner): likeness of the edge / of neighbouring lines inside (median)")
for nm,q in (("left to right",g.T),("top to bottom",g)):
    print(" ",nm,[(k,round(c(q[-1][k:k+64],q[0][k:k+64]),2),round(float(np.median([c(q[i][k:k+64],q[i+1][k:k+64]) for i in range(0,511,3) if q[i][k:k+64].std()*q[i+1][k:k+64].std()>0])),2)) for k in range(0,512,64)])
    j=np.r_[0:r-5,512-r+5:512];n=np.r_[r+5:512-r-5]
    e=lambda s,ix:c(q[-1][ix],np.roll(q[0],s)[ix])
    for lab,ix in (("within the copy",j),("between",n)):
        v=np.array([e(s,ix) for s in range(512)]);print("   %s (%d pixels): %.3f, rank among 512 moves %d"%(lab,len(ix),v[0],(v>=v[0]).sum()))
# broken edge: the picture just inside the border against just outside, pixel pairs along the four sides, at both places
def border(q):
    out={}
    for t in (-20,-15,-10,-5,-1,0,1,5,10,15,20):
        u=[];w=[]
        R=r+t
        for sy in (1,-1):
            for sx in (1,-1):
                for k in range(4,R-4):
                    yy=cy+sy*k;xx=cx+sx*(R-k)
                    u.append(q[yy%512,xx%512]);w.append(q[(yy+sy)%512,(xx+sx)%512])     # one step outwards, two diagonal lines on
        out[t]=round(float(c(np.array(u),np.array(w))),3)
    return out
print("likeness of each diagonal line with the one a step further out; 0 = the edge")
print("  square in the middle:",border(g));print("  square at the corners:",border(np.roll(g,(256,256),(0,1))))
# picture
def crop(q):
    p=q[cy-r-12:cy+r+13,cx-r-12:cx+r+13].astype(np.uint8);im=Image.fromarray(p).resize((p.shape[1]*2,)*2,0);D=ImageDraw.Draw(im);k=12*2;z=im.size[0]
    D.line([(z//2,k-2),(z-k+2,z//2),(z//2,z-k+2),(k-2,z//2),(z//2,k-2)],fill=(255,140,0),width=2);return im
A,B=crop(I),crop(np.roll(I,(256,256),(0,1)))
W=Image.new("RGB",(A.width*2+20,A.height),(255,255,255));W.paste(A,(0,0));W.paste(B,(A.width+20,0));W.save("analysis/mnat-repo/pictures/brother-square.png")
