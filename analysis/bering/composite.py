import sys,subprocess,numpy as np
from PIL import Image
src,out=sys.argv[1:]
raw=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",src,"-map","0:v:0","-fps_mode","passthrough","-pix_fmt","rgb24","-f","rawvideo","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,50,50,3); m=a.mean((1,2)); n=len(m); print("frames",n)
top=a[:,:10].mean((1,2)); bot=a[:,40:].mean((1,2)); print("frames with split top/bottom",(np.abs(top-bot).max(1)>20).sum())
y=m-m.mean(0); N=1<<(2*n).bit_length(); ac=sum(np.fft.irfft(np.abs(np.fft.rfft(y[:,c],N))**2,N)[:n//3] for c in range(3)); ac/=ac[0]
L=np.arange(20,len(ac)); pk=[l for l in L[1:-1] if ac[l]>ac[l-1] and ac[l]>=ac[l+1]]; pk.sort(key=lambda l:-(ac[l]-np.median(ac[max(1,l-25):l+25]))); print([(int(l),round(float(ac[l]),3)) for l in pk[:14]])
W=int(sys.argv[3]) if len(sys.argv)>3 else pk[0] if False else int(pk[0])
# every pixel row of the video as finer samples: treat each frame's 50 rows as 50 sub-samples
for w in sorted({int(p) for p in pk[:3]}):
    h=n//w; im=m[:h*w].reshape(h,w,3).round().astype(np.uint8); k=max(1,900//w); Image.fromarray(im).resize((w*k,h*k),0).save(f"{out}/c{w}.png"); print(w,h)
