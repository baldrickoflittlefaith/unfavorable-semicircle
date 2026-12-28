import json,re
def rnd(seed,n,N):   # .NET Random, written from the published algorithm
    M=2147483647; w=lambda x:(x+2**31)%2**32-2**31
    a=[0]*56; mj=w(161803398-abs(seed)); mj+=M*(mj<0); a[55]=mj; mk=1
    for i in range(1,55):
        k=21*i%55; a[k]=mk; mk=w(mj-mk); mk+=M if mk<0 else 0; mj=a[k]
    for _ in range(4):
        for i in range(1,56): a[i]=w(a[i]-a[1+(i+30)%55]); a[i]+=M if a[i]<0 else 0
    p,q,o=0,21,[]
    for _ in range(n):
        p=p%55+1; q=q%55+1; r=a[p]-a[q]; r-=(r==M); r+=M*(r<0); a[p]=r; o.append(int(r*(1/M)*N))
    return o
f=rnd(27353390,14000,101); D={}
for x in json.load(open("analysis/tweets/depth.json")):
    m=re.search(r"(\d+)\s+http",x["text"])
    if m: D[int(m[1])]=x["extended_entities"]["media"][0]["video_info"].get("duration_millis")
g=[i for i in D if i>6709 and i<14000]; a={i for i in g if D[i]==2000}; b={i for i in g if f[i]==11}; print(len(g),len(a),len(b),len(a&b))
