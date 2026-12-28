import numpy as np,subprocess,sys
S=sys.argv[1]
def png(a,p,z=1):
    a=np.repeat(np.repeat(a,z,0),z,1); subprocess.run(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","gray","-s",f"{a.shape[1]}x{a.shape[0]}","-i","-",p],input=a.astype(np.uint8).tobytes(),check=True)
for k,s,w in (("brother",30,100),("belt",2,365),("rate",1,128)):
    m=np.load(f"{S}/ref7/my_{k}.npy")[::s]; im=np.round(m.astype(float)*255/38).astype(np.uint8).T.reshape(50,w,w); np.save(f"{S}/ref7/im_{k}.npy",im)
    q=3 if w>300 else 1
    t=im[:, :w//q*q, :w//q*q].reshape(50,w//q,q,w//q,q).mean((2,4)) if q>1 else im
    n=t.shape[1]+4; sh=np.full((5*n,10*n),90,np.uint8)
    for i in range(50): sh[i//10*n:i//10*n+n-4, i%10*n:i%10*n+n-4]=t[i]
    png(sh,f"{S}/sh_{k}.png")
    png(im[2],f"{S}/c3_{k}.png",{100:5,365:1,128:4}[w])
