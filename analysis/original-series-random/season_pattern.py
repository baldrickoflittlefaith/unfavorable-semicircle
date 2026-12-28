"""Match pattern of a .NET candidate over a season's first 80 videos ('#' match, '.' not).  usage: season_pattern.py LETTERS N SEED K P"""
import sys
f,N,seed,K,P=sys.argv[1],int(sys.argv[2]),*map(int,sys.argv[3:6])
let=[int(l.split()[1]) for l in open(f)][:80]; MB=2147483647
a=[0]*56; mj=161803398-abs(seed); a[55]=mj; mk=1
for i in range(1,55):
    ii=21*i%55; a[ii]=mk; mk=mj-mk; mk+=MB if mk<0 else 0; mj=a[ii]
for _ in range(4):
    for i in range(1,56):
        a[i]-=a[1+(i+30)%55]; a[i]+=MB if a[i]<0 else 0
ix,ip=0,21; out=[]
for n in range(80):
    for j in range(K):
        ix=ix%55+1; ip=ip%55+1; r=a[ix]-a[ip]; r-= r==MB; r+=MB if r<0 else 0; a[ix]=r
        if j==P: out.append(r*N//MB)
print(seed,K,P,''.join('#' if x==y else '.' for x,y in zip(out,let)))
