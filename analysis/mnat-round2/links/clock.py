"T4: is the time in the header a better clock than the time of the file? python3 -B clock.py CLOCK.tsv; run from the project folder."
import csv,sys,collections as C,math,datetime as D
T=list(csv.DictReader(open(sys.argv[1]),delimiter="\t"))
for k in("original","brill"):
    d=[int(r["file_time"])-int(r["header_time"]) for r in T if r["kind"]==k and int(r["header_time"])>0];n=sum(r["kind"]==k for r in T)
    c=C.Counter(x if -1<=x<=5 else "6 to 49" if 5<x<50 else "50 to 70" if x<=70 and x>5 else "over 70" if x>70 else "below" for x in d);print(k,n,"files,",len(d),"with a header time; file minus header, s:",dict(c.most_common()))
B=[(int(r["number"]),int(r["file_time"]),int(r["header_time"])) for r in T if r["kind"]=="brill" and r["number"].isdigit() and int(r["header_time"])>0 and int(r["number"])<49999]
B.sort();one={}
for b in B:one.setdefault(b[0],b)
B=[one[k] for k in sorted(one)];q=[(a,b) for a,b in zip(B,B[1:]) if b[0]==a[0]+1]
print("BRILL with a header time: %d, neighbours %d; wrong order by file time %d (ties %d), by header time %d (ties %d)"%(len(B),len(q),sum(b[1]<a[1] for a,b in q),sum(b[1]==a[1] for a,b in q),sum(b[2]<a[2] for a,b in q),sum(b[2]==a[2] for a,b in q)))
P=lambda s:D.datetime.strptime(s[:19],"%Y-%m-%d %H:%M:%S").replace(tzinfo=D.timezone.utc).timestamp()
db={r["youtube_id"]:P(r["upload_time_as_listed"]) for r in csv.DictReader(open("sources/web-finds/google-sheets/nonbrill_database_2016-02-23.tsv",encoding="utf-8"),delimiter="\t")}
hd={r["youtube_id"]:int(r["header_time"]) for r in T if int(r["header_time"])>0}
S=C.defaultdict(list)
for r in csv.DictReader(open("analysis/videos.csv",encoding="utf-8")):
    if r["series"]=="unnamed":S[r["season"]].append((int(r["order"]),int(float(r["time_utc_epoch"])),r["youtube_id"],tuple(map(int,(r["r"],r["g"],r["b"])))))
step=lambda a,b:sum(abs(x-y) for x,y in zip(a,b))/3
mean=lambda L:sum(step(a[3],b[3]) for a,b in zip(L,L[1:]))/(len(L)-1)
better=worse=0;G=L_=0;print("season clips with-header moved30-90 | step by file, by header, by the listed time")
for s in sorted(S,key=lambda x:int(x)):
    L=sorted(S[s]);n=len(L);h=[x for x in L if x[2] in hd]
    if len(h)<n*.9 or n<20:print(s,n,len(h),"left out");continue
    H=sorted(h,key=lambda x:(hd[x[2]],x[0]));U=sorted((x for x in h if x[2] in db),key=lambda x:(db[x[2]],x[0]));m=[x for x in h if 30<=x[1]-hd[x[2]]<=90];ph={x[2]:i for i,x in enumerate(H)};pf={x[2]:i for i,x in enumerate(h)}
    A=[]
    for x in m:
        a=lambda Q,i:[step(x[3],Q[j][3]) for j in(i-1,i+1) if 0<=j<len(Q)]
        u,v=a(h,pf[x[2]]),a(H,ph[x[2]]);u,v=sum(u)/len(u),sum(v)/len(v);A.append((u,v))
        if u!=v:G+=v<u;L_+=v>u
    f,g=mean(h),mean(H)
    if n>=100:better+=g<f;worse+=g>f
    print(s,n,len(h),len(m),"| %.2f %.2f %.2f"%(f,g,mean(U)),"| moved clips, step at old and new place: %.1f %.1f"%tuple(sum(z)/len(A) for z in zip(*A)) if A else "")
n=G+L_;z=(G-n/2)/math.sqrt(n/4) if n else 0
print("seasons of 100 or more: header better in %d, worse in %d; moved clips nearer to their neighbours at the new place %d, at the old %d, z = %.1f"%(better,worse,G,L_,z))
