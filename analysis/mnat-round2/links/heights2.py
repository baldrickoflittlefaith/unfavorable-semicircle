"T5b: exact resting heights. Run from the project folder."
import numpy as np,subprocess,glob
for k in("WINGSET","SQEN","RESQEN","JALV","HARVEST","LANYARD","LONE","RAPID"):
    f=[g for g in glob.glob("one-offs/second-channel/*") if k in g and not(k=="SQEN" and "RESQEN" in g)][0]
    x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-t","1500","-i",f,"-map","0:a:0","-af","pan=mono|c0=c0","-f","f32le","-"],stdout=subprocess.PIPE).stdout,np.float32);y=x[1:-1];r=y[(abs(y-x[:-2])<.004)&(abs(y-x[2:])<.004)]
    h,e=np.histogram(r,np.arange(-1.101,1.102,.002));s=np.convolve(h,np.ones(9)/9,"same");c=(e[1:]+e[:-1])/2
    def pk(a,b):
        m=(c>a)&(c<b);i=np.flatnonzero(m)[s[m].argmax()];return c[i],h[abs(c-c[i])<.03].sum()/len(r)
    print("%-8s resting %.2f |"%(k,len(r)/len(x)),"  ".join("%+.3f (%.1f%%)"%(p,100*q) for p,q in(pk(-1.1,-.8),pk(-.6,-.36),pk(-.12,.12),pk(.36,.6),pk(.8,1.1))),"| between (0.24, 0.71) %.1f%%"%(100*((abs(abs(r)-.24)<.03)|(abs(abs(r)-.71)<.03)).mean()))
    if k=="WINGSET":
        t=np.flatnonzero((abs(y-x[:-2])<.004)&(abs(y-x[2:])<.004))/44100
        print("   by 20 s:",[tuple(round(100*float((abs(r[(t>=a)&(t<a+20)]-q)<.03).mean())) for q in(-.95,-.475,0,.475,.95)) for a in range(0,int(len(x)/44100),20)])
