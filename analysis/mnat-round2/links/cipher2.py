"T1b and T1c: names the replaced signs of the page. Run after cipher.py, from the project folder."
import runpy,io,contextlib,random,collections,csv
with contextlib.redirect_stdout(io.StringIO()):g=runpy.run_path("analysis/mnat-round2/links/cipher.py")
W,S,R,a,t=g["W"],g["S"],g["R"],g["a"],g["t"]
T={}
def name(v,k):
    if k not in T:T[k]=[(chr(ord(c)+k).encode(),c) for c in list(W)+[chr(i) for i in range(33,127)]]
    b=[(max(abs(x+3-y) for x,y in zip(v,e)),c) for e,c in T[k] if len(e)==len(v) and all(abs(x+3-y)<=(1.0 if i==0 else 0.55) for i,(x,y) in enumerate(zip(v,e)))]
    return min(b)[1] if b else None
def old(v,k):
    L={chr(ord(c)+k).encode()[0] for c in W}
    u=[x+3 for x in v];n=len(u)
    for l in sorted((l for l in L if abs(l-u[0])<1.0 and (l>=224)==(n==3)),key=lambda l:abs(l-u[0])):
        try:c=chr(ord(bytes([l]+[int(round(x)) for x in u[1:]]).decode())-k)
        except (UnicodeDecodeError,ValueError,TypeError):continue
        if c in W:return c
for k in range(9):print("moved back by %d: %d of %d named (%.1f%%)"%(k,n:=sum(name(v,k) is not None for v in S),len(S),100*n/len(S)))
N=[name(v,3) for v in S];C=collections.Counter(x for x in N if x in W);print("} and ~:",N.count("}"),N.count("~"));print("not named:",[[round(x+3,2) for x in v] for v,n in zip(S,N) if n is None])
print("kinds on the page: %d; "%len(C)," ".join("%s%d"%(c,C[c]) for c in sorted(C,key=W.get)));print("absent:",[c for c in sorted(W,key=W.get) if c not in C])
O=collections.Counter(chr(ord(x)-3) for x in a+t if ord(x)>126 and x not in "·•”“" and chr(ord(x)-3) in W);print("post and tweet: %d signs, %d kinds; not on the page: %s"%(sum(O.values()),len(O),[c for c in O if c not in C]))
def rank(v):
    s=sorted(range(len(v)),key=v.__getitem__);r=[0]*len(v);i=0
    while i<len(s):
        j=i
        while j+1<len(s) and v[s[j+1]]==v[s[i]]:j+=1
        for q in range(i,j+1):r[s[q]]=(i+j)/2
        i=j+1
    return r
def cor(x,y):
    m=sum(x)/len(x);n=sum(y)/len(y);return sum((i-m)*(j-n) for i,j in zip(x,y))/(sum((i-m)**2 for i in x)*sum((j-n)**2 for j in y))**.5
K=sorted(set(C)|set(O));x=rank([C[c] for c in K]);y=rank([O[c] for c in K]);r=cor(x,y);rng=random.Random(2);z=0
for _ in range(10000):rng.shuffle(y);z+=cor(x,y)>=r
print("rank correlation of the counts over %d kinds: %.3f, reached by %d of 10,000 exchanges"%(len(K),r,z))
rows=[r for r in R if r["bytes"] in "23"]
with open("analysis/mnat-round2/links/cipher-signs.tsv","w") as f:
    f.write("place\trow\tcolumn\tmeasured\tstored sign\tsign three places back\tnumber on the poem's path\n")
    for r,n in zip(rows,N):f.write("\t".join([r["place"],r["row"],r["column"],r["measured"],chr(ord(n)+3) if n else "","U+%04X %s"%(ord(n),n) if n else "",r["number on the poem's path"]])+"\n")
print("tweet, three places back:",repr("".join(chr(ord(c)-3) if ord(c)>32 else c for c in t)))
