"""python3 -B read.py OUTFOLDER : read the dots off MWire's picture. Rules in CHECKS.txt"""
import sys,csv,numpy as np
from PIL import Image
from scipy import ndimage as nd
O=sys.argv[1]; A=np.array(Image.open('sources/web-finds/imgur/BcV2zCW.png').convert('RGB')).astype(int); G=A.max(2)
G=G.copy(); G[:2]=0; G[294:]=0   # grey window border, rows 0-1 and 294
H=G*(G>60)
def fit(p):
    best=(-1,)
    x=np.arange(len(p))
    for s in np.arange(5.5,6.2001,.005):
        for o in np.arange(0,s*2,.05):
            c=o+s*np.arange(50); c=c[c<len(p)-.5]
            if len(c)<49: continue
            v=np.interp(c,x,p).mean()-np.interp(np.clip(c+s/2,0,len(p)-1),x,p).mean()
            if v>best[0]: best=(v,s,o,len(c))
    return best
fx=fit(H.sum(0)); fy=fit(H.sum(1)); print('columns: contrast %.0f spacing %.3f first centre %.2f cells %d'%fx); print('rows:    contrast %.0f spacing %.3f first centre %.2f cells %d'%fy)
cx=fx[2]+fx[1]*np.arange(50); cy=fy[2]+fy[1]*np.arange(50)
L,n=nd.label(G>60); com=np.array(nd.center_of_mass(G>60,L,range(1,n+1))); area=nd.sum(G>60,L,range(1,n+1))
u=(com[:,1]-cx[0])/fx[1]; v=(com[:,0]-cy[0])/fy[1]; near=(abs(u-u.round())<.25)&(abs(v-v.round())<.25)
print('separate blobs',n,'within a quarter cell of a centre: all %.3f'%near.mean(),' of %d with 9+ pixels: %.3f'%((area>=9).sum(),near[area>=9].mean()),' of those one cell in size (9-60 px): %.3f'%near[(area>=9)&(area<=60)].mean())
S={}
ix=np.arange(G.shape[1]);iy=np.arange(G.shape[0])
for r in range(50):
    for c in range(50):
        a,b=int(round(cy[r])),int(round(cx[c])); w=G[max(0,a-1):a+2,max(0,b-1):b+2]
        cell=G[np.ix_(abs(iy-cy[r])<=fy[1]/2,abs(ix-cx[c])<=fx[1]/2)]; col=A[min(a,293),min(b,298)]
        S[r,c]=(int(w.max()) if w.size else 0,int((cell>60).sum()),int(((cell>40)&(cell<=60)).sum()),*map(int,col))
occ=np.array([[S[r,c][0]>60 for c in range(50)] for r in range(50)]); sure=occ&np.array([[S[r,c][1]>=9 for c in range(50)] for r in range(50)])
sec=np.zeros((50,50),bool)   # second reading: each blob, or each brightness peak of a blob that spans several cells
for i in range(n):
    if area[i]<=45: q=[(v[i],u[i])]
    else:
        m=(L==i+1); d=nd.distance_transform_edt(m); pk=m&(d==nd.maximum_filter(d,5))&(d>=1.5); k,j=nd.label(pk); q=[((a-cy[0])/fy[1],(b-cx[0])/fx[1]) for a,b in nd.center_of_mass(pk,k,range(1,j+1))]
    for a,b in q:
        a,b=int(round(a)),int(round(b))
        if 0<=a<50 and 0<=b<50: sec[a,b]=1
print('occupied',occ.sum(),'sure',sure.sum(),'unsure',(occ&~sure).sum(),'cells with only dark leftovers',sum(1 for k in S if S[k][0]<=60 and S[k][2]>=4))
print('second reading',sec.sum(),'cells agreeing %.4f of 2500; of cells in either %.3f'%((sec==occ).mean(),(sec&occ).sum()/(sec|occ).sum()),'only first',(occ&~sec).sum(),'only second',(sec&~occ).sum())
np.savez(O+'/picture.npz',occ=occ,sure=sure,sec=sec,cx=cx,cy=cy)
with open(O+'/lost-dots.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow('column row confidence bright_pixels peak red green blue'.split())
    for (r,c),s in S.items():
        if occ[r,c]: w.writerow([c,r,'sure' if sure[r,c] else 'unsure',s[1],s[0],*s[3:]])
Z=6; B=np.repeat(np.repeat(A.astype(np.uint8),Z,0),Z,1)
for r in range(50):
    for c in range(50):
        if occ[r,c]:
            a,b=int((cy[r]+.5)*Z),int((cx[c]+.5)*Z); B[max(0,a-2):a+3,max(0,b-2):b+3]=(0,255,0) if sure[r,c] else (255,220,0)
Image.fromarray(B).save(sys.argv[2]+'/check.png')
