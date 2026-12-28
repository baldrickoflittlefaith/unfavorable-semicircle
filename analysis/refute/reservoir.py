"""R3. HARVEST's bottom panel against the shorelines of whole degree tiles (JRC water, public): every position, claimed scale and turn only.
usage: reservoir.py TILE.tif ...   Prints the highest places of every tile. One band of latitude at a time, scaled for its latitude."""
import sys,numpy as np,math
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from scipy.ndimage import gaussian_filter,zoom,uniform_filter,map_coordinates
from scipy.fft import rfft2,irfft2,fft2,ifft2,next_fast_len
r=np.fromfile("viewer/composites/one-offs/harvest.rgb",np.uint8).reshape(700,750,3); r=r[:,np.arange(750)%15!=8][330:626,:632].astype(np.float32)
blk=(r.max(2)<30).astype(np.float32); ok=uniform_filter((r[...,2]>127).astype(np.float32),11)<.3
MPP=15.8; G=30.0; f=MPP/G     # one cell of the comparison = 30 m
def field(a,s):               # orientation field, blind to which side is brighter
    gy,gx=np.gradient(gaussian_filter(a,s)); g=gx+1j*gy; return (g*g/(np.abs(g)+1e-6)).astype(np.complex64)
w=gaussian_filter(ok.astype(np.float32),2); P=field(np.where(ok,blk,blk[ok].mean()),3.8)*(w>.7)   # 60 m on the ground
P=zoom(P.real,f,order=1)+1j*zoom(P.imag,f,order=1); P=P.astype(np.complex64); h,wd=P.shape; Pe=np.sqrt((np.abs(P)**2).sum()); print('panel in cells',P.shape,flush=True)
M=(np.abs(P)>0).astype(np.float32); allv=[]
for fn in sys.argv[1:]:
    im=Image.open(fn); W,H=im.size; lon0=float(fn.split('_')[-4].rstrip('W')) if False else None
    import re; lo,la=map(int,re.search(r'_(\d+)W_(\d+)N',fn).groups()); d=10/W; best=[]
    step=1000   # a quarter of a degree (2000 went over 3 GB)
    for y0 in range(0,H,step):
        lat=la-(y0+step/2)*d; mx=d*111320*math.cos(math.radians(lat)); my=d*111320
        a=np.asarray(im.crop((0,y0,W,min(H,y0+step+640)))).astype(np.float32); a=((a>=50)&(a<=100)).astype(np.float32)
        ny,nx=int(a.shape[0]*my/G),int(W*mx/G); Q=zoom(a,(ny/a.shape[0],nx/W),order=1); del a
        F=field(Q,2.0); E=np.abs(F)**2; ov=wd+8
        for x0 in range(0,nx,3000):
            C=F[:,x0:x0+3000+ov]; 
            if C.shape[1]<=wd or C.shape[0]<=h: continue
            s=[next_fast_len(C.shape[0]),next_fast_len(C.shape[1])]
            c=ifft2(fft2(C,s)*np.conj(fft2(P,s)))[:C.shape[0]-h,:C.shape[1]-wd].real
            e=irfft2(rfft2(E[:,x0:x0+3000+ov],s)*np.conj(rfft2(M,s)),s)[:C.shape[0]-h,:C.shape[1]-wd]
            floor=np.abs(F).mean()**2*M.sum()*.25+1e-3; v=c/(Pe*np.sqrt(np.maximum(e,max(floor,2.0)))); allv.append((v.size,float(v.sum()),float((v**2).sum())))
            for _ in range(4):
                j=np.unravel_index(v.argmax(),v.shape); t=float(v[j]); cy=(j[0]+h/2)*G/my*d; cx=(x0+j[1]+wd/2)*G/mx*d
                best.append((t,la-y0*d-cy,lo-cx)); v[max(0,j[0]-40):j[0]+40,max(0,j[1]-40):j[1]+40]=-1
    best=sorted(best,reverse=True); u=[]
    for b in best:
        if all(abs(b[1]-q[1])>.01 or abs(b[2]-q[2])>.02 for q in u): u.append(b)
    n=sum(a[0] for a in allv); m=sum(a[1] for a in allv)/n; sd=(sum(a[2] for a in allv)/n-m*m)**.5
    print(f"{lo}W {la}N: places so far {n:.3g}, mean {m:.4f}, spread {sd:.4f} | highest: "+'; '.join(f"{t:.3f} at {a:.4f} N {b:.4f} W" for t,a,b in u[:4]),flush=True)
