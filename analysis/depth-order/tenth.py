"""574016 runs 0.32 s past the end of sound 6. Does that match the start of any DEPTH sound? python3 -I tenth.py EDGES FOLD 574016.mp4
Marks, set before running: 0.9 or more is the tenth cut; under 0.7 for all means it is not in DEPTH. Yardstick: the same length of start, known joins."""
import sys,subprocess,numpy as np
m=np.load(sys.argv[1])["med"].astype(float);Z=np.load(sys.argv[2]);S,E=Z["S0"].copy(),Z["E0"].copy();S[35]-=798;E[35]-=798
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[3],"-vn","-ac","1","-ar","44100","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(float)
P=4094;o=[36,45,51,52,95,26,71,48,6];last=np.flatnonzero(np.abs(x)>8)[-1]
def c(a,b):return float(a@b/np.sqrt((a@a)*(b@b)+1))
for k in range(10):
    q=P+k*101529;L=11000;r=[]
    for j in range(100):r.append((max(c(x[q+1100+d:q+L+d],m[j][S[j]+1100:S[j]+L]) for d in range(-300,301,2)),j+1))
    r.sort(reverse=True);print("cut",k+1,"starts at %.3f s"%(q/44100),"| best starts",[(round(a,2),b) for a,b in r[:3]],"| known:",o[k] if k<9 else "none")
print("sound in 574016 ends at %.3f s, %.3f s after the tenth cut would start"%(last/44100,(last-P-9*101529)/44100))
print("last 5 ms steps before the end, peak:",[int(np.abs(x[last-220*(k+1):last-220*k+1]).max()) for k in range(10)][::-1])
for j in (24,36,37):
    v=m[j-1];a=np.flatnonzero(np.abs(v[S[j-1]-600:S[j-1]+99928])>8);print("sound",j,"first loud sample",int(a[0])-600,"last",int(a[-1])-600-99328,"(from its fitted edges)")
fs=[];fe=[]
for j in range(100):
    v=np.abs(m[j]);a,b=S[j],E[j];fs.append(v[a:a+500].max());fe.append(v[b-500:b].max())
print("silent openings or endings (first/last 11 ms under 30):",[i+1 for i in range(100) if fs[i]<30],[i+1 for i in range(100) if fe[i]<30])
