"""Contact sheet: each image next to its contrast-equalised version.
usage: sheet.py out.jpg [-n] files...   (-n: plain image only)"""
import sys, numpy as np, cv2
a=sys.argv[2:]; plain=a[0]=='-n'; a=a[1:] if plain else a; T=190; cells=[]
def fit(im):
    h,w=im.shape[:2]; s=T/max(h,w); im=cv2.resize(im,(max(1,int(w*s)),max(1,int(h*s))),interpolation=cv2.INTER_AREA); c=np.full((T+16,T,3),90,np.uint8); c[:im.shape[0],:im.shape[1]]=im; return c
for f in a:
    im=cv2.imread(f)
    if im is None: continue
    c=fit(im)
    if not plain: c=np.hstack([c,fit(cv2.cvtColor(cv2.equalizeHist(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)),cv2.COLOR_GRAY2BGR))])
    cv2.putText(c,'/'.join(f.split('/')[-2:]),(2,T+12),0,0.4,(0,255,255),1); cells.append(c)
n=10 if plain else 5
while len(cells)%n: cells.append(np.zeros_like(cells[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(cells[i:i+n]) for i in range(0,len(cells),n)]),[1,85])
