import re,glob,os,numpy as np,time
U=np.frombuffer(b"ABCDEFGHIJKLMNOPQRSTUVWXYZ",np.uint8)
names=sorted({p for f in glob.glob("/tmp/work/wk/*.html") for p in re.split("[_ ]",os.path.basename(f)[:-5]) if re.fullmatch("[A-Z]{4,}",p)}-{"STRANGE"})|{"FREEBIRD"} if 0 else sorted({p for f in glob.glob("/tmp/work/wk/*.html") for p in re.split("[_ ]",os.path.basename(f)[:-5]) if re.fullmatch("[A-Z]{4,}",p)}|{"RETIO","CULLET","LANYARD","BRING","FREEBIRD"})
print(len(names),names)
raw=open("transcripts/point.txt").read().strip(); let=np.array([ord(c)-65 for c in raw if c.isalpha()]); pos=[i for i,c in enumerate(raw) if c.isalpha()]
W=[[ord(c)-65 for c in n] for n in names]
def scan(a):   # difference patterns make every shift testable at once
    res=[]
    for n,w in zip(names,W):
        L=len(w); d=(a-w[0])%26; ok=np.arange(len(a)-L+1); best=1
        for l in range(1,L):
            ok=ok[(a[ok+l]-w[l])%26==d[ok]]
            if len(ok)==0: break
            best=l+1
            if l+1>=4: last=ok
        if best>=4: res+=[(best,n,int(i),int(d[i])) for i in last]
    return res
R=scan(let); R.sort(reverse=True); print("letters used",len(let)); print([(l,n[:l],"of",n,"shift back",s,"at POINT",pos[i],"-",pos[i+l-1]) for l,n,i,s in R][:14])
rng=np.random.default_rng(3); t=time.time(); a6=0;both=0;N=0;jl=0
while time.time()-t<45 and N<4000:
    r=scan(rng.permutation(let)); N+=1; a6+=max([x[0] for x in r],default=0)>=6
    sh={x[3] for x in r if x[0]>=6}; both+=any(x[0]==len(x[1]) and x[3] in sh and x[0]<6 or (x[0]>=6 and sum(y[3]==x[3] and y[0]==len(y[1]) and y[1]!=x[1] for y in r)>0) for x in r)
print("shuffles",N,"| any name matching 6+ letters",a6/N,"| that plus a complete second name at same shift",both/N)
i=[x for x in R if x[1]=="JALVINSACH"][0]; s=i[3]; dec="".join(chr((c-s)%26+65) for c in let); k=i[2]; print("around it:",dec[max(0,k-40):k],"[",dec[k:k+10],"]",dec[k+10:k+50]); print("LOVE at",[m.start() for m in re.finditer("LOVE",dec)],"JALVIN at",k)
import collections; c=collections.Counter(dec); n=len(dec); print("IoC*26",round(26*sum(v*(v-1) for v in c.values())/n/(n-1),3),"(English ~1.7, random 1.0)")
