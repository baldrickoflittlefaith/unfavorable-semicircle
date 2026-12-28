import numpy as np,sys,re,random
S=sys.argv[1]; c=np.load(S+"/c5.npy"); W=238
L="""By the swing of the square man
the tide of the seawater
seeps beneath the hidden rock
In the murkiness a generation will soon arrive
Violet orange often gives rise to the blue moon of yesteryear
A day in a drop, is an ocean in a monsoon
To generate clouds a storm becomes frightened.
A synchronized system is well distilled.
While, truth is carefully allocated
Such is a message of a simple thing.
A source of lost ancient wishes.
The time of tommorow is the bed of tracks
Hidden best of all is the distortion in flesh
The aggregate is abrasive, the
A time for new ages, comes wind of silence
For the lost past, is a answer to hope
The future has penmanship,
Ink of its work as already been split.""".split("\n")
print("letters and spaces in the claimed text",sum(map(len,L)),"rows on the page",len(c)//W)
# column: position drifts slowly. state = place in the page; every row moves 234..241 on. Text row k costs |value-letter|, capped.
def cost(txt,cap=12,SIDE=2):
    n=len(txt); tgt=np.array([ord(ch) for ch in txt],float); N=len(c); INF=1e9
    D=np.full(N,INF); D[180:300]=np.minimum(np.abs(c[180:300]-tgt[0]),cap); back=[]
    for k in range(1,n):
        E=np.full(N,INF); b=np.zeros(N,np.int16)
        for d in range(234,242):
            z=np.full(N,INF); z[d:]=D[:-d]+(0 if 235<=d<=240 else 2); m=z<E; E[m]=z[m]; b[m]=d
        z=np.full(N,INF); z[1:]=D[:-1]+SIDE; m=z<E; E[m]=z[m]; b[m]=1
        E=E+np.minimum(np.abs(c-tgt[k]),cap); back.append(b); D=E
    j=int(D.argmin()); tot=D[j]; path=[j]
    for b in back[::-1]: j-=int(b[j]); path.append(j)
    return tot/n,path[::-1]
real=" ".join(L); s,p=cost(real); v=c[p]; t=np.array([ord(q) for q in real]); lt=t!=32
e=v-t; print("claimed text: mean miss %.2f | letters: within 3 %.3f, spaces that are empty %.3f | places used %d to %d"%(s,(np.abs(e[lt])<=3).mean(),(np.abs(e[~lt])<=5).mean(),p[0],p[-1]))
print("letter correlation",round(float(np.corrcoef(v[lt],t[lt])[0,1]),4))
random.seed(1); R=[]
for i in range(6):
    w=real.split(" "); random.shuffle(w); R.append(cost(" ".join(w))[0])
print("same words, shuffled:",np.round(R,2).tolist())
o=re.sub(r"\s+"," ",open(sys.argv[2],errors="ignore").read()); O=[cost(o[k:k+len(real)])[0] for k in (3000,9000,16000)]; print("other English text:",np.round(O,2).tolist())
print("my own letters along that path:"); out="".join(chr(int(round(q))) if 41<q<127 else " " for q in v); k=0
for l in L: print("  ",l,"\n   "+out[k:k+len(l)]); k+=len(l)+1
