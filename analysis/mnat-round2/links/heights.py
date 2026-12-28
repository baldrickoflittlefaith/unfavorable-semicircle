"T5: heights at which the wave rests. Run from the project folder."
import numpy as np,subprocess,glob,os,resource
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30))
for f in sorted(glob.glob("one-offs/second-channel/*")+glob.glob("one-offs/first-channel/*QUOT*")+glob.glob("one-offs/ot-channel/*")):
    n=subprocess.run(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=channels","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip()
    if not n:continue
    n=int(n.split(",")[0]);H=np.zeros((n,301));tot=0;rest=np.zeros(n);full=np.zeros(n)
    p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1","-t","3600","-i",f,"-map","0:a:0","-f","f32le","-"],stdout=subprocess.PIPE)
    while True:
        b=p.stdout.read(4*n*2_000_000)
        if len(b)<4*n*100:break
        x=np.frombuffer(b[:len(b)//(4*n)*4*n],np.float32).reshape(-1,n);tot+=len(x)
        for c in range(n):
            y=x[:,c];r=(np.abs(y[1:-1]-y[:-2])<.01)&(np.abs(y[1:-1]-y[2:])<.01)&(np.abs(y[1:-1])<1.5)&(np.abs(y[1:-1])>=0);z=y[1:-1][r];z=z[z!=0];rest[c]+=len(z);H[c]+=np.histogram(z,np.linspace(-1.505,1.505,302))[0]
    p.wait()
    for c in range(n):
        h=H[c]/max(rest[c],1);s=np.convolve(h,np.ones(3),"same");w=np.convolve(h,np.ones(5),"same");k=[i for i in range(3,298) if s[i]==s[i-3:i+4].max() and w[i]>=.02 and s[i]>1.5*np.median(s[max(0,i-12):i+13])]
        print("%-28s %s share resting %.2f: %s"%(os.path.basename(f).rsplit(".",1)[0][:22]+os.path.splitext(f)[1],"mono" if n==1 else "LR"[c],rest[c]/tot," ".join("%.2f(%.0f%%)"%((i-150)/100,100*w[i]) for i in k)),flush=True)
