"""Separate check: are the titles of 10 April 2016 the first number of .NET Framework's Random(milliseconds).Next(1000000)?
The generator is written here from its published description (Knuth's subtractive method, seed 161803398, 4 rounds) and run for every
millisecond of the day around one assumed start of the computer; the same is done for other assumed starts.
Use: python3 coordinator_check.py april-10-cells.tsv"""
import sys,csv,numpy as np
M=2147483647
def first(seed):                                           # the first number of Random(seed), for an array of seeds
    a=np.zeros((56,len(seed)),np.int64); mj=161803398-np.abs(seed); mj=np.where(mj<0,mj+0,mj); a[55]=mj; mk=np.ones(len(seed),np.int64)
    for i in range(1,55):
        k=21*i%55; a[k]=mk; mk=mj-mk; mk=np.where(mk<0,mk+M,mk); mj=a[k]
    for _ in range(4):
        for i in range(1,56): a[i]-=a[1+(i+30)%55]; a[i]=np.where(a[i]<0,a[i]+M,a[i])
    r=a[1]-a[22]; r=np.where(r==M,r-1,r); r=np.where(r<0,r+M,r); return (r*(1.0/M)*1000000).astype(np.int64)
print("Random(0).Next(1000000) = %d (documented first sample 0.72624...)"%first(np.array([0]))[0])
R=list(csv.DictReader(open(sys.argv[1]),delimiter="\t")); print(len(R),"clips; columns",list(R[0]))
def ms(h): a,b,c=h.split(":"); return (1460246400000+int(round((int(a)*3600+int(b)*60+float(c))*1000)))   # milliseconds since 1970, for 10 April 2016
Q=[(int(r["title"]),ms(r["listed_time_UTC"]),ms(r["moment_from_the_title_UTC"])) for r in R if r["moment_from_the_title_UTC"].count(":")==2 and r["listed_time_UTC"].count(":")==2]; print(len(Q),"with a listed time")
t0,l0,m0=Q[0]
def hits(off,shuffle=None):                                # titles met by some millisecond from 0.5 s before to 5 s after the listed second
    n=0
    for i,(t,l,m) in enumerate(Q): t=t if shuffle is None else Q[shuffle[i]][0]; n+=bool((first((np.arange(l-500,l+5000)+off)%M)==t).any())
    return n
off=int(sys.argv[2]); print("start value %d + time in ms: %d of %d titles met"%(off,hits(off),len(Q)))
g=np.random.default_rng(1); print("  the same titles in random orders:",[hits(off,g.permutation(len(Q))) for _ in range(3)])
print("  other starts:",[hits(off+int(x)) for x in g.integers(20000,4e7,4)],"| expected by chance about %.1f"%(len(Q)*5500/1e6))
