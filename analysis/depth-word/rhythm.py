# Do 574016's words follow the rhythm of the 36-character reading?  python rhythm.py > rhythm.txt   (project folder)
import json,re,subprocess,sys,tempfile,numpy as np
F="archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4"
o=subprocess.run([sys.executable,"analysis/voice-hunt/words574016.py",F,"analysis/voice-hunt/inputs/voice-reading-16k.npy","viewer/review/segments.json",tempfile.mkdtemp()],capture_output=True,text=True).stdout
seg=eval(re.search(r"segments (\[.*?\)\])",re.sub(r"np\.float64\(([\d.]+)\)",r"\1",o)).group(1)); t=np.array([a for a,b in seg]); print("574016 words, start-end:",seg)
S=json.load(open("viewer/review/segments.json")); s=np.array([q["start"] for q in S]); e=np.array([q["start"]+q["length"] for q in S]); AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
print("gaps:",np.diff(t).round(2),"mean %.3f sd %.3f | the reading: mean %.3f sd %.3f"%(np.diff(t).mean(),np.diff(t).std(),np.diff(s).mean(),np.diff(s).std()))
def run(t,name):
    n=len(t); R=[]
    for d,ref in (("forwards",s),("backwards",-e[::-1])):
        for k in range(36-n+1):
            r=ref[k:k+n]; a,b=np.polyfit(r,t,1); a=min(max(a,.5),2); c=(t-a*r).mean(); R.append((float((t-a*r-c).std()),d,k,round(1/a,3)))
    R.sort(); b=R[0]; q=next(x for x in R if x[1]!=b[1] or abs(x[2]-b[2])>1)
    L=lambda x:(AL if x[1]=="forwards" else AL[::-1])[x[2]:x[2]+n]
    even=np.polyfit(np.arange(n),t,1); print(f"{name}: best {b[0]:.3f} s at {L(b)} {b[1]} speed {b[3]}; next {q[0]:.3f} at {L(q)} {q[1]}; perfectly even spacing would leave {(t-np.polyval(even,np.arange(n))).std():.3f}")
run(t,"starts, all words"); run(t[1:],"starts, without the first")
