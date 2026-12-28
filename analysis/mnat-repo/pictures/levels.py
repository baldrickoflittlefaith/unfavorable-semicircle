"LOVE, SQEN, RESQEN, JALVINSACH, BRING, DIAGONAL: at which heights does the wave rest? Run from the project folder."
import numpy as np, subprocess, glob, resource
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
def wave(f,*o):return np.frombuffer(subprocess.run(["ffmpeg","-v","error",*o,"-i",f,"-f","f32le","-ac","1","-ar","44100","-"],stdout=subprocess.PIPE).stdout,np.float32)
for n,o in (("LOVE",()),("SQEN.",()),("RESQEN",()),("JALVINSACH",("-ss","1000","-t","300")),("♐BRING",()),("DIAGONAL",("-ss","100","-t","300"))):
    f=sorted(glob.glob("one-offs/second-channel/*"+n+"*"),key=lambda x:"RE" in x.split("/")[-1] and n[0]!="R")[0]
    w=wave(f,*o)
    # only places where the wave is flat: three neighbours within 0.03
    flat=w[1:-1][(np.abs(np.diff(w))[1:]<.03)&(np.abs(np.diff(w))[:-1]<.03)]
    h,e=np.histogram(flat,np.arange(-1.3,1.31,.02));m=(e[1:]+e[:-1])/2
    s=np.convolve(h,[.25,.5,.25],"same")
    pk=[i for i in range(3,len(s)-3) if s[i]==s[i-3:i+4].max() and s[i]>.004*h.sum()]
    print(f.split("/")[-1],"flat share %.2f"%(len(flat)/len(w)),"peaks (height, share within 0.06, height of the lowest place before the next as part of the lower peak):")
    print("   ",[(round(float(m[i]),2),round(float(h[i-3:i+4].sum()/h.sum()),3),round(float(s[i:j+1].min()/min(s[i],s[j])),2) if j else "-") for i,j in zip(pk,pk[1:]+[None])])
