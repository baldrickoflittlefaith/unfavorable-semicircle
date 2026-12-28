import subprocess,numpy as np,glob
f=glob.glob('PROJECT_FOLDER/one-offs/first-channel/*LOCK-P5*')[0]
for t in(60,300,600,900,1200,1500):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-t','20','-i',f,'-f','f32le','-'],capture_output=True).stdout,'<f4').reshape(-1,2)
    out=[]
    for c in(0,1):
        s=x[:,c];best=None
        r=[]
        for L in(128,160,320,480,11808,12320,8960,20480):
            a=s[:-L];b=s[L:];r.append((L,round(float(np.corrcoef(a,b)[0,1]),2)))
        out.append(r)
    print(t,'L',out[0],'\n    R',out[1])
