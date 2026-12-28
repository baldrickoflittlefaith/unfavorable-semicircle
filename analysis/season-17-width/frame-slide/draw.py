"""draw.py : before and after, for the eye only. Season 17 as judged; seasons 4 and 5 whole (straighten2), same rules, not judged"""
import sys; sys.path.insert(0,'analysis/season-17-width/frame-slide'); from frame_slide import *
from PIL import Image,ImageDraw,ImageFont
O=A.replace('straighten4/all/','straighten2/out/'); K=np.exp(-.5*(np.arange(-3,4)/.8)**2); T=lambda s:ImageFont.load_default(size=s); L=[]
def pic(x,p,W,k):
    H=p.max()//W+1; b=np.zeros((H*W,3)); m=np.zeros(H*W); b[p]=x; m[p]=1; g=lambda v:np.stack([np.convolve(r,K,'same') for r in np.stack([np.convolve(r,K,'same') for r in v.reshape(H,W)]).T]).T
    q=np.maximum(g(m),1e-3); f=np.stack([g(b[:,j])/q for j in range(3)],-1); return Image.fromarray(np.clip(f,0,255).astype(np.uint8)).resize((k*W,k*H),0)
for S,W,f in (('17',116,'work/season-17-width/all/true-116.npz'),('4',92,O+'4-92.npz'),('5',100,O+'5-100.npz')):
    z=np.load(f); x=np.clip(z['x'].astype(float),0,255); p=z['pos'].astype(int); p=p-p[0]; seen=~z['hid'] if 'hid' in z.files else np.ones(len(p),bool); q,sl=slides(x,p,W,seen); s1=frame(x,p,W); s2=frame(x,q,W); print(S,'frame',s1,'slides',sl,'frame after',s2)
    V=[('as placed',p),(f'whole image moved: seam (column {s1[0]}) at the edge',p+(-s1[0])%W),(f'slides at rows {", ".join(str(a) for a,_,_ in sl) or "none"}',q),('slides, then moved to its seam',q+(-s2[0])%W)]
    P=[(t,pic(x,v,W,5)) for t,v in V]; w=P[0][1].width+14; I=Image.new('RGB',(w*4,max(i.height for _,i in P)+60),(245,245,245)); d=ImageDraw.Draw(I); d.text((6,2),f'Season {S}, {W} wide, smoothed. Drawings only: neither step is shown to help',fill=0,font=T(20))
    for j,(t,i) in enumerate(P): d.text((6+j*w,30),t,fill=(70,70,70),font=T(16)); I.paste(i,(6+j*w,54))
    L.append(I)
G=Image.new('RGB',(max(i.width for i in L),sum(i.height+14 for i in L)),(245,245,245)); y=0
for i in L: G.paste(i,(0,y)); y+=i.height+14
G.save('work/season-17-width/best-alignments/frame-and-slides.png'); print(G.size)
