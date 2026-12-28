import pickle,sys,re,subprocess,collections,numpy as np
S=sys.argv[1]; A,lab,mem,path=pickle.load(open(S+"/clips.pkl","rb"))
AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
sp=[h for h in A if len(A[h])<16000*6 and A[h].std()>1e-4]
F={}
N=1<<18
for h in sp: a=A[h]-A[h].mean(); a=a/np.linalg.norm(a); F[h]=np.fft.rfft(a,N)
ncc=lambda x,y:np.abs(np.fft.irfft(F[x]*np.conj(F[y]),N)).max()
par={h:h for h in sp}
def find(x):
    while par[x]!=x: x=par[x]
    return x
sc=[]
for i,x in enumerate(sp):
    for y in sp[:i]:
        s=ncc(x,y); sc.append(s)
        if s>.96: par[find(x)]=find(y)
sc=np.array(sc); print("pair scores: >.99",(sc>.99).sum(),".96-.99",((sc>.96)&(sc<=.99)).sum(),".9-.96",((sc>.9)&(sc<=.96)).sum(),".8-.9",((sc>.8)&(sc<=.9)).sum())
G=collections.defaultdict(list); [G[find(h)].append(h) for h in sp]
hs=[h for h in lab if lab[h]==AL]; f=path[mem[hs[0]][0]]
al=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f,"-map","0:a:0","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float); print("alphabet clip",len(al)/16000,"s",f[-40:])
def locate(a):
    a=a-a.mean(); e=np.convolve(a*a,np.ones(800)/800,"same"); k=np.flatnonzero(e>e.max()*.02); a=a[k[0]:k[-1]+1]; n=len(a)
    m=1<<(len(al)+n).bit_length(); c=np.fft.irfft(np.fft.rfft(al,m)*np.conj(np.fft.rfft(a,m)),m)[:max(1,len(al)-n)]
    cs=np.concatenate([[0],np.cumsum(al*al)]); en=np.sqrt(np.maximum(cs[n:n+len(c)]-cs[:len(c)],1e-9))*np.linalg.norm(a); q=np.abs(c)/en
    o=int(q.argmax()); s=q[o]; q[max(0,o-3000):o+3000]=0; return o/16000,s,q.max(),n/16000
R=[]
for g in G.values():
    L=collections.Counter(); u=0
    for h in g:
        if h in lab: L[lab[h]]+=len(mem[h])
        else: u+=len(mem[h])
    r=max(g,key=lambda h:len(mem[h])); R.append((locate(A[r]),L,u,len(g),g))
R.sort(key=lambda r:r[0][0]); print("recordings",len(R)); good=[r for r in R if r[0][1]>.8]; print("located in alphabet clip",len(good))
for r in R:
    if r[0][1]>.5 or sum(r[1].values())+r[2]>20: print("%.2fs score %.2f next %.2f len %.2f"%r[0],"| labels",dict(r[1]),"| unlabelled videos",r[2],"| clips",r[3])
pickle.dump(R,open(S+"/rec.pkl","wb"))
