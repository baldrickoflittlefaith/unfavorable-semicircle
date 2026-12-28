"""I of CHECKS.txt: where in the left channel do the two copies of the Hearthstone icon begin and end?
  python3 -I -B analysis/lock-right/icon_layout.py LOCK.f32 > analysis/lock-right/icon_layout.txt      (from the project's top folder)"""
import sys, numpy as np
from PIL import Image
R=48000; x=np.fromfile(sys.argv[1],"<f4").reshape(-1,2)[:,0].astype(float); im=Image.open("sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png").convert("RGBA")
st=lambda a:np.diff(a,axis=1,append=a[:,:1])
for n,a,b in ((256,0,190),(192,150,290),(128,270,340),(96,270,340),(64,270,360)):
    row=n*4*32; m=np.asarray(im.resize((n,n),Image.LANCZOS)).astype(float); m=m[:,::-1,:3].mean(2)*(m[:,::-1,3]>128); s=st(m); s-=s.mean(1,keepdims=True); o=[]
    for off in range(0,row,row//32):                                                   # 32 starting points inside a row
        i0=a*R+off; k=(b*R-off-a*R)//row; r=x[i0:i0+k*row].reshape(k,n,128).mean(2); r=st(r-r.mean(1,keepdims=True)); r-=r.mean(1,keepdims=True)
        F=np.fft.rfft(r,axis=1); G=np.fft.rfft(s,axis=1).conj()
        for y in range(-n+min(40,n//2),k-min(40,n//2)):                                                    # icon row 0 at sound row y; at least 40 rows inside
            p=slice(max(y,0),min(y+n,k)); q=slice(p.start-y,p.stop-y); c=np.fft.irfft((F[p]*G[q]).sum(0),n)/np.sqrt((r[p]**2).sum()*(s[q]**2).sum()); j=int(abs(c).argmax()); o.append((abs(c[j]),c[j],i0+y*row+j*128 if j<n//2 else i0+y*row+(j-n)*128,p.stop-p.start))
    o.sort(reverse=True); t=o[0]; far=next(q for q in o if abs(q[2]-t[2])>3*row)
    print(f"{n} pixels: likeness {t[1]:+.3f} over {t[3]} rows; first pixel at {t[2]/R:.2f} s, last at {(t[2]+n*row)/R:.2f} s; best place more than 3 rows away {far[0]:.3f}; next {[(round(q[0],3),round(q[2]/R,2)) for q in o[1:4]]}")
