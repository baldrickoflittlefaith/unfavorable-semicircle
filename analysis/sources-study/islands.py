"""Compare the FEND shape with every island of 2 to 100,000 sq km in a public coastline file (GSHHG 'gshhs_f.b').
usage: islands.py fendmask.png gshhs_f.b out.tsv sheet.png
Shapes are filled, centred, scaled to equal area, and compared in 72 turns and mirrored: score = overlap / union."""
import sys,numpy as np,cv2
cv2.setNumThreads(1); N=96
def norm(m):  # filled mask -> centred equal-area affine
    M=cv2.moments(m,True); return M['m10']/M['m00'],M['m01']/M['m00'],M['m00']
A=N*N*0.13
g=cv2.imread(sys.argv[1],0); m=(cv2.resize(g,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)<150).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))
n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+s[1:,4].argmax()).astype(np.uint8); c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m[:]=0; cv2.drawContours(m,c,-1,1,-1)
def turn(m,th,fl,out=N):
    x,y,a=norm(m); k=(A*(out/N)**2/a)**.5; R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]])*k; R[:,0]*=fl; return cv2.warpAffine(m.astype(np.float32),np.c_[R,np.array([out/2,out/2])-R@[x,y]],(out,out),flags=cv2.INTER_AREA)
T=np.stack([turn(m,i*np.pi/36,f).ravel() for f in (1,-1) for i in range(72)]); T=(T>.5).astype(np.float32); st=T.sum(1)
raw=np.fromfile(sys.argv[2],'>i4'); p=0; rows=[]; polys={}
while p<len(raw):
    i,cnt,flag,w,e,so,no,area,af,cont,anc=raw[p:p+11]; xy=raw[p+11:p+11+2*cnt].reshape(-1,2)/1e6; p+=11+2*cnt
    ar=area/10.0**((flag>>26)&63)
    if (flag&255)!=1 or cnt<40 or not 2<=ar<=1e5: continue
    x=(xy[:,0]-xy[:,0].mean())*np.cos(np.radians(xy[:,1].mean())); y=-(xy[:,1]-xy[:,1].mean()); q=np.c_[x,y]; q=(q-q.min(0))/np.ptp(q,0).max()*400+10
    r=np.zeros((420,420),np.uint8); cv2.fillPoly(r,[np.round(q).astype(np.int32)],1); t=(turn(r,0,1)>.5).ravel().astype(np.float32); inter=T@t; iou=inter/(st+t.sum()-inter); k=iou.argmax()
    rows.append((iou[k],i,k,xy[:,1].mean(),(xy[:,0].mean()+180)%360-180,ar)); polys[i]=r
rows.sort(reverse=True); print(len(rows),'islands'); s=np.array([r[0] for r in rows]); print('median %.3f, 99%% %.3f'%(np.median(s),np.quantile(s,.99)))
open(sys.argv[3],'w').writelines('%.3f\tid %d\tturn %d\tmirror %d\tlat %.3f\tlon %.3f\t%.1f km2\n'%(r[0],r[1],r[2]%72*5,r[2]>71,*r[3:]) for r in rows[:200])
cells=[]
for r in rows[:15]:  # target (turned as matched) in red, island in cyan, overlap white
    k=r[2]; a=turn(m,k%72*np.pi/36,1 if k<72 else -1,190); b=turn(polys[r[1]],0,1,190); z=(np.dstack([b,b,a])*255).astype(np.uint8).copy(); cv2.putText(z,'%.2f  %.1f,%.1f'%(r[0],r[3],r[4]),(3,185),0,.42,(0,255,255),1); cells.append(z)
cv2.imwrite(sys.argv[4],np.vstack([np.hstack(cells[i:i+5]) for i in range(0,15,5)]))
