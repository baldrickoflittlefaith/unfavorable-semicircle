"""The pictures for the page: locus-grid-straightened.png (X-rays before and after the tilt is undone, then every slice as cells) and slices-axis-0/1/2.png"""
import numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
W="analysis/locus-grid/work/"; P=np.load(W+"piece.npy"); U=np.load(W+"U.npy"); ok=~np.isnan(U[:,0]); P,U=P[ok],U[ok]; C=np.load(W+"cells.npy")
ft=ImageFont.truetype(next(p for p in subprocess.run(["fc-list",":","file"],capture_output=True,text=True).stdout.replace(":","").split() if p.endswith("DejaVuSans.ttf")),17)
def xray(a,b,s,size=560):
    x,y=a-(a.min()+a.max())/2,b-(b.min()+b.max())/2; H,_,_=np.histogram2d(-y*s,x*s,bins=size,range=[[-size/2,size/2]]*2); f=np.fft.fftfreq(size); H=np.fft.ifft2(np.fft.fft2(H)*np.exp(-2*np.pi**2*1.6**2*(f[:,None]**2+f**2))).real
    return Image.fromarray((np.clip(H/np.percentile(H[H>1e-3],99.7),0,1)*255).astype(np.uint8))
def slices(ax,px,nc,width):
    T=np.moveaxis(C,ax,0)[1:-1]; T=[t for t in T if (t>=10).any()]; ims=[]
    for k,t in enumerate(T):
        a=np.clip(t/80,0,1).T[::-1]; im=Image.fromarray((40+215*a**.8).astype(np.uint8)*(t.T[::-1]>=5)).resize((a.shape[1]*px,a.shape[0]*px),0); ims.append((k+1,(t>=10).sum(),im))
    w,h=ims[0][2].size; nr=-(-len(ims)//nc); g=(width-nc*w)//(nc+1); out=Image.new("L",(width,nr*(h+34)),18); d=ImageDraw.Draw(out)
    for i,(k,c,im) in enumerate(ims): x,y=g+i%nc*(w+g),i//nc*(h+34)+26; out.paste(im,(x,y)); d.text((x,y-22),"slice %d"%k,fill=220,font=ft)
    return out
w=1740; S=slices(1,7,7,w); im=Image.new("L",(w,640+S.size[1]+50),18); d=ImageDraw.Draw(im)
for i,(n,x) in enumerate((("As posted: seen from the front",xray(P[:,0],P[:,1],2.15)),("Turned to face the grid (end on)",xray(U[:,2],U[:,0],2.15*4.95)),("The same, from the side",xray(U[:,0],U[:,1],2.15*4.95)))): im.paste(x,(15+i*575,45)); d.text((15+i*575,14),n,fill=235,font=ft)
d.text((15,620),"Slice by slice through the grid. One square = one cell. Black = empty, brighter = more points",fill=235,font=ft); im.paste(S,(0,655)); im.save("analysis/locus-grid/locus-grid-straightened.png"); print(im.size)
for a in range(3): slices(a,9,7,2100).save("analysis/locus-grid/slices-axis-%d.png"%a)
