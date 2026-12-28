import sys,glob; sys.path.insert(0,sys.argv[1]); from lib import *
sr=4000; x=np.memmap(glob.glob(R+"/pcm/*HARVEST*")[0],np.int16,"r"); T=templates(sr); seg=json.load(open(V)); st0={s["letter"]:s["start"]-.03 for s in seg}
N=1<<19
def scores(t0,letters=AL,tol=.03):
    st=int((t0-10)*sr); st=max(st,0); a=x[st:st+80*sr].astype(float); C=Chunk(a,N,sr,(90,1700),1,len(a)); r=[]
    for c in letters:
        i=int((t0+st0[c])*sr)-st
        if i<0 or i>=len(a)-2000: r.append((c,-1,0)); continue
        q=C.ncc(np.fft.rfft(T[AL.index(c)],N),len(T[AL.index(c)])); w=int(tol*sr); lo=max(0,i-w); j=int(q[lo:i+w].argmax()); r.append((c,round(float(q[lo:i+w].max()),2),round((lo+j-i)/sr,3), round(float(np.quantile(q,.999)),2)))
    return r
t0=16980.39-st0["2"]; print("alphabet at",t0); print(scores(t0))
for tc in(1.15-st0["G"]+st0["C"],416.89,738.27,2108.17,4128.66,12075.56,22414.37): print("C at",tc,[(a[0],a[1],a[3]) if len(a)>3 else a for a in scores(tc-st0["C"],"ABCDEFGHI")])
# context repeats around each C: correlate 8 s before / after between occurrences
tt=[416.89,738.27,1024.67,2108.17,4128.66,12075.56,15605.84,17072.6,22414.37,22832.21,23137.91,23584.70,23932.0]
def cut(t,a,b): return x[int((t+a)*sr):int((t+b)*sr)].astype(float)
for a,b in((-9,-1),(1,9),(-1,1)):
    M=np.zeros((13,13))
    for i in range(13):
        for j in range(13):
            y=cut(tt[i],a-.05,b+.05); M[i,j]=Chunk(y,1<<16,sr,(90,1900),1,400).ncc(np.fft.rfft(cut(tt[j],a,b),1<<16),int((b-a)*sr)).max()
    print(a,b); print(M.round(2))
