# usage: python after2.py OUTDIR > after2.txt     (added after after.py)  BREADTH's discs, and cuts through LOCUS, ROOT, DIAGONAL and DUAL
import sys; sys.path.insert(0,"analysis/shape-views")
from views import *
O=sys.argv[1]; U=distinct(S["breadth"]()); d=U-np.median(U,0); R=np.linalg.norm(d,axis=1)
for a,b in ((92,140),(55,75),(25,40)):
    q=d[(R>a)&(R<b)]; print("BREADTH, %d to %d from the centre: %d points; within 4 levels of the plane"%(a,b,len(q)),", ".join("%s %.2f"%(n,(np.abs(q@v)/2**.5<4).mean()) for n,v in (("red=green",[1,-1,0]),("green=blue",[0,1,-1]),("red=blue",[1,0,-1]))),"| any of the three %.2f"%(np.min([np.abs(q@v)/2**.5 for v in ([1,-1,0],[0,1,-1],[1,0,-1])],0)<4).mean())
W=Image.new("RGB",(4*Z+36,4*(Z+30)),(24,24,26)); dr=ImageDraw.Draw(W)
for j,n in enumerate(("locus-piece","root","diagonal","dual")):
    _,Q,k=load(n)
    for i,(ax,l) in enumerate(((2,"cut across blue"),(0,"cut across red"),(1,"cut across green"),(2,"cut across blue, further back"))):
        m=(.4 if i==3 else .15)*np.ptp(Q[:,2]) if ax==2 else .5*np.ptp(Q[:,ax]); s=np.abs(Q[:,ax]-m)<1.5; o={2:(0,1),0:(2,1),1:(0,2)}[ax]; h=np.zeros((256,256)); np.add.at(h,(255-Q[s][:,o[1]].clip(0,255).astype(int),Q[s][:,o[0]].clip(0,255).astype(int)),1); a=nd.gaussian_filter(h,.8); W.paste(im(a/max(np.percentile(a[a>.02],95),1e-6)),(i*(Z+12),j*(Z+30)+26)); dr.text((i*(Z+12)+4,j*(Z+30)+4),n.upper()+", "+l,fill="white",font=F(16))
W.save(O+"/cuts.png")
