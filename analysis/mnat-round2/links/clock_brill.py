"T4b: BRILL clips whose file time and header time differ by 50 to 70 s: which fits the neighbours in number? python3 -B clock_brill.py CLOCK.tsv"
import csv,sys,statistics as st
T={}
for r in csv.DictReader(open(sys.argv[1]),delimiter="\t"):
    if r["kind"]=="brill" and r["number"].isdigit() and int(r["header_time"])>0 and int(r["number"])<49999:T.setdefault(int(r["number"]),(int(r["file_time"]),int(r["header_time"])))
for lo,hi in((50,70),(6,49),(71,10**7)):
    a=b=0;E=[]
    for n,(f,h) in T.items():
        if not lo<=f-h<=hi:continue
        q=[T[m] for m in range(n-5,n+6) if m!=n and m in T]
        L=[T[m][0]-T[m][1] for m in range(n-5,n+6) if m!=n and m in T]
        x=[(m,T[m][0]) for m in range(n-5,n+6) if m!=n and m in T and T[m][0]-T[m][1]<=5]
        l=[t for m,t in x if m<n];u=[t for m,t in x if m>n]
        if not l or not u:continue
        e=(l[-1]+u[0])/2;a+=abs(h-e)<abs(f-e);b+=abs(h-e)>abs(f-e);E.append((abs(h-e),abs(f-e)))
    print("file minus header %d to %d s: %d clips with neighbours; header nearer %d, file nearer %d; middle miss header %.0f s, file %.0f s"%(lo,hi,len(E),a,b,st.median(x[0] for x in E),st.median(x[1] for x in E)))
