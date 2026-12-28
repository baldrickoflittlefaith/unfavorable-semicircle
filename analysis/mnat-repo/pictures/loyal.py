"LOYAL: rows that return after 64, and the end of the sound. Run from the project folder."
import numpy as np, subprocess, glob, resource
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
I=np.fromfile("viewer/composites/one-offs/loyal.rgb",np.uint8).reshape(-1,3)[1:].reshape(256,256,3).astype(float)
c=lambda u,v:float(np.corrcoef(u.ravel(),v.ravel())[0,1])
for nm,x in (("left half",I[:,:128]),("right half",I[:,128:])):
    for part,lo,hi in (("rows 0 to 127",0,128),("rows 128 to 255",128,256),("all",0,256)):
        p=x[lo:hi].mean(2);h=hi-lo
        s={k:c(p[:h-k],p[k:]) for k in range(2,h//2+h//4+1)}
        o=sorted(s,key=s.get,reverse=True)[:4];print(nm,part,"best distances",[(k,round(s[k],3)) for k in o],"64:",round(s[64],3),"median %.3f"%np.median(list(s.values())))
print("left half against right half, best of all moves: ",end="")
a=I[:,:128].mean(2);b=I[:,128:].mean(2);a=(a-a.mean())/a.std();b=(b-b.mean())/b.std()
r=np.fft.ifft2(np.conj(np.fft.fft2(a))*np.fft.fft2(b)).real/a.size;print(round(r.max(),3),np.unravel_index(r.argmax(),r.shape),"at the same place",round(r[0,0],3))
f=glob.glob("one-offs/ot-channel/*LOYAL*")[0];print(f)
w=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss","2155","-i",f,"-f","s16le","-ac","1","-ar","44100","-"],stdout=subprocess.PIPE).stdout,np.int16)
z=np.flatnonzero(np.abs(w)>300);print("last loud sample at %.3f s; end of file %.3f s; largest after it by 0.1 s: %d"%(2155+z[-1]/44100,2155+len(w)/44100,np.abs(w[z[-1]+4410:]).max()))
v=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-t","2","-i",f,"-f","s16le","-ac","1","-ar","44100","-"],stdout=subprocess.PIPE).stdout,np.int16)
print("first loud sample at %.4f s"%(np.flatnonzero(np.abs(v)>300)[0]/44100))
print("steady values 7,285.675 a second = 2 x %.4f; 44,100 / that = %.5f; mnat's slowing 12.1059394"%(7285.675/2,44100/(7285.675/2)))
