# independent Random; replaces the letters / titles of real.txt by generated ones, with videos lost
import random,sys
M=2147483647
def w(x): return (x+2**31)%2**32-2**31
class Net:
    def __init__(s,seed):
        a=[0]*56; mj=161803398-seed; mk=1; a[55]=mj
        for i in range(1,55):
            j=21*i%55; a[j]=mk; mk=w(mj-mk); mk=mk+M if mk<0 else mk; mj=a[j]
        for _ in range(4):
            for i in range(1,56):
                a[i]=w(a[i]-a[1+(i+30)%55])
                if a[i]<0:a[i]+=M
        s.a=a;s.i=0;s.p=21
    def next(s,n):
        s.i=s.i%55+1; s.p=s.p%55+1; r=w(s.a[s.i]-s.a[s.p])
        if r==M:r-=1
        if r<0:r+=M
        s.a[s.i]=r; return int(r*(1.0/M)*n)
if __name__=="__main__":
    g=Net(1); assert [int(g.next(M)) for _ in range(3)][0] in (534011718,534011717)
    mode,seed,loss,step=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
    random.seed(5); R=[list(map(int,l.split())) for l in open('real.txt')]
    g=Net(seed)
    for r in R:
        if r[0]!=int((sys.argv+["16"])[5]): continue
        while True:
            d=[g.next(x) for x in ([37]+[1000000]*(step-1) if mode=='letters' else [1000000]+[37]*(step-1))]
            if random.random()>=loss: break
        r[1 if mode=='letters' else 2]=d[0]
    for r in R: print(*r)
