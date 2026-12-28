"""Planted BRILL, written apart from brill.cu: .NET Random(seed), K numbers a clip, the letter is draw P.  Keeps BRILL's transcribed numbers.  usage: plant_brill.py SEED K P"""
import sys
seed,K,P=map(int,sys.argv[1:4]); MB=2147483647
a=[0]*56; mj=161803398-abs(seed); a[55]=mj; mk=1
for i in range(1,55):
    ii=21*i%55; a[ii]=mk; mk=mj-mk
    if mk<0: mk+=MB
    mj=a[ii]
for _ in range(4):
    for i in range(1,56):
        a[i]-=a[1+(i+30)%55]
        if a[i]<0: a[i]+=MB
ix,ip=0,21
def nxt():
    global ix,ip
    ix=ix%55+1; ip=ip%55+1
    r=a[ix]-a[ip]
    if r==MB: r-=1
    if r<0: r+=MB
    a[ix]=r; return r
nums=[int(l.split()[0]) for l in open('brill_letters.txt')]
want=set(nums); out=[]
for n in range(max(nums)+1):
    d=[nxt() for _ in range(K)]
    if n in want: out.append(f"{n} {int(d[P]*(1.0/MB)*37)}\n")
sys.stdout.writelines(out)
