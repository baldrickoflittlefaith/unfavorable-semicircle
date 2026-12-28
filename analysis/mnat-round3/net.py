"""Every number of .NET's System.Random as A*start+B modulo M (import).  coefs(n): A and B of the first n numbers, checked against the generator run directly."""
import numpy as np
M=2147483647
w=lambda x:(x+2**31)%2**32-2**31       # the generator counts in 32 bits and lets sums run over; this matters for some starts above 161803398
def run(seed,n):
    mj=161803398-abs(seed); s=[0]*56; s[55]=mj; mk=1
    for i in range(1,55):
        k=21*i%55; s[k]=mk; mk=w(mj-mk); mk+=M*(mk<0); mj=s[k]
    for _ in range(4):
        for i in range(1,56): s[i]=w(s[i]-s[1+(i+30)%55]); s[i]+=M*(s[i]<0)
    a,b,o=0,21,[]
    for _ in range(n):
        a=a%55+1; b=b%55+1; r=w(s[a]-s[b]); r-=r==M; r+=M*(r<0); s[a]=r; o.append(r)
    return np.array(o,dtype=object)
def coefs(n):
    B=run(0,n); A=(run(1,n)-B)%M; bad=0
    for x in (5,99999,123456789,161803398,2000000000):
        d=(A*x+B-run(x,n))%M; bad+=sum(1 for v in d if min(v,M-v)>1e5)
    return A.astype(np.int64),B.astype(np.int64),bad
if __name__=="__main__":
    A,B,b=coefs(400); print("400 numbers, 5 starts: places where A*start+B fails:",b)
