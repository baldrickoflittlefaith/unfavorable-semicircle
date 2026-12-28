"""4b: HARVEST's notes laid over the tunes we hold. python tunes.py NAME FILE START LENGTH ORDERS   (NAME=check: python tunes.py check REDLOC DELOCK)"""
import sys,subprocess,numpy as np; from lines import *
r=5512.5; HOP=.03
def rd(f,a,d): 
    y=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-ss",a,"-t",d,"-i",f,"-map","0:a:0","-ac","1","-ar","11025","-f","f32le","-"],capture_output=True,check=True).stdout,"<f4").astype(float); return resample_poly(y,1,2)
nb=24*7; lo=20.; base=24*np.log2(33.5/lo); rng=np.random.default_rng(4); sp=np.exp(np.arange(np.log(1/8),np.log(8)+.001,.04)); sh=range(-48,49)
if sys.argv[1]!="check":
    nm,f,a,d,K=sys.argv[1:]; x=rd(f,a,d); C=picture(x,r,HOP,lo,nb,.2); t=search(C,HOP,base,path(),sp,sh); L=[search(C,HOP,base,path(rng.permutation(11)),sp,sh)[0] for _ in range(int(K))]
    print("%s (%.1f s): best %.3f at %.2f times as long, %+.1f semitones, from %.1f s | shuffled orders: typical %.3f, highest %.3f, %d of %d do as well"%(nm,len(x)/r,t[0],t[1],t[2],t[3],np.median(L),max(L),sum(v>=t[0] for v in L),len(L)),flush=True)
else:
    C=picture(rd(sys.argv[3],"0","100000"),r,HOP,lo,nb,.2); 
    for a in (75,105,135,165,195,225):
        Q=np.diff(picture(rd(sys.argv[2],str(a),"30"),r,HOP,lo,nb,.2),axis=1); W=int(.3/HOP); P=[]
        for j in range(0,Q.shape[1]-W+1,W): P.append((j*HOP,(j+W)*HOP,Q[int(24*np.log2(80/lo)):int(24*np.log2(1000/lo)),j:j+W].sum(1).argmax()+int(24*np.log2(80/lo))-base))
        t=search(C,HOP,base,P,sp,sh); L=[]
        for _ in range(20): o=rng.permutation(len(P)); L.append(search(C,HOP,base,[(p[0],p[1],P[k][2]) for p,k in zip(P,o)],sp,sh)[0])
        print("REDLOC %d s: best %.3f at %.3f times as long (true 0.658), %+.1f semitones (true +8.5), DELOCK %.1f s | shuffled highest %.3f"%(a,t[0],t[1],t[2],t[3],max(L)),flush=True)
