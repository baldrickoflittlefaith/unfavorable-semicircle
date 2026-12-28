import sys,csv,pickle,collections; sys.path.insert(0,sys.argv[1]); from lib import *
A=pickle.load(open(S+"/clips.pkl","rb"))[0]; g=collections.defaultdict(list)
for x in csv.DictReader(open(S+"/hunt/videos.csv")): g[x['audio_md5']].append(x)
sr=4000; n=1<<16; T=templates(sr); TF=[np.fft.rfft(t,n) for t in T]; ok=collections.Counter(); lo=[]
for h,v in g.items():
    if h not in A or A[h].std()<1e-5: continue
    a=resamp(A[h][:int(6*16000)],16000,sr); r=[]
    for w in(0,1):
        C=Chunk(a,n,sr,(90,1700),w,len(a)); M=np.array([C.ncc(F,len(t)) for F,t in zip(TF,T)]); r.append((M.max(1),M.argmax(1)/sr))
    lab=v[0]['char']; k=int(r[0][0].argmax()); s=np.sort(r[0][0]); kw=int(r[1][0].argmax())
    if len(lab)==1:
        ok[(lab==AL[k],v[0]['series'])]+=1; lo.append((s[-1],s[-1]-s[-2],h[:8],lab,AL[k]))
        if lab!=AL[k] or v[0]['title'].endswith('114994') or h[:8]=='b600c31c' or s[-1]<.8: print(h[:8],"label",lab,"n",len(v),"seasons",sorted({x['season'] for x in v}),"raw",AL[k],s[-1].round(3),"2nd",s[-2].round(3),"white",AL[kw],r[1][0][kw].round(3),"at",r[0][1][k])
print(ok); lo.sort(); print(lo[:6]); print(sorted(lo,key=lambda q:q[1])[:6])
