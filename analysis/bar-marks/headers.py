"""Type, quantiser and size of every frame, from the headers only.   PY -B analysis/bar-marks/headers.py WORK   (writes WORK/NAME.head.npy: 1 = I or key frame, quantiser, bytes)"""
import sys,re,subprocess,numpy as np
def head(f,skip=0):
    p=subprocess.Popen(["nice","ffmpeg","-nostdin","-v","verbose","-threads","1","-i",str(f),"-map","0:v:0","-c","copy","-bsf:v","trace_headers","-f","null","-"],stdin=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True,errors="replace"); out=[]
    for l in p.stderr:
        if "Packet:" in l: out.append([0,-1,int(re.search(r"Packet: (\d+)",l)[1])])
        elif " frame_type " in l: out[-1][0]=int(l.split("=")[-1])==0
        elif " base_qindex " in l: out[-1][1]=int(l.split("=")[-1])
        elif " slice_type " in l: out[-1][0]=int(l.split("=")[-1])%5==2
        elif " slice_qp_delta " in l: out[-1][1]=26+int(l.split("=")[-1])
    return np.array(out,np.int32)
if __name__=="__main__":
    sys.path.insert(0,"analysis/sn-bars"); from extract import files
    for n in("rate","brother","belt"):
        h=[head(f) for f in files(n)]; a=np.concatenate(h); np.save(f"{sys.argv[1]}/{n}.head.npy",a)
        print(n,len(a),"frames; I or key",int(a[:,0].sum()),"; quantiser 1, 10, 25, 50, 75, 90, 99%:",np.percentile(a[:,1],[1,10,25,50,75,90,99]).tolist(),"; bytes",round(a[:,2].mean(),1),"I",round(a[a[:,0]==1,2].mean(),1),flush=True)
        if n!="rate": print("   mean bytes per video",[round(x[:,2].mean()) for x in h],"\n   mean quantiser per video",[round(float(x[:,1].mean()),1) for x in h])
        if n!="brother": s=2 if n=="belt" else 1; [print(f"   frame {k+1} of a set: I {a[k::s,0].mean():.3f}, quantiser {a[k::s,1].mean():.1f}, bytes {a[k::s,2].mean():.0f}") for k in range(s)]
