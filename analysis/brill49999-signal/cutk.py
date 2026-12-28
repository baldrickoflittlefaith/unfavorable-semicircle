import sys; sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__))); from cut import *
def pre(u,sg):
    z=-.5*(u/sg)**2-np.log(sg*2.5066); g=np.arange(45,123,3)[:,None]; c=np.log(.97*np.exp(-.5*((u[None]-g)/sg)**2).mean(0)/(sg*2.5066)+.03/300); return z,np.r_[0,np.cumsum(c)]
def cutk(u,k,sg=18.,M=60,back=False):
    n=len(u); z,C=pre(u,sg); B=np.full(n+1,-1e18); P=np.zeros(n+1,int); B[:M+5]=0; Z3=z[1:-2]+z[2:-1]+z[3:]  # Z3[s]=z[s+1..s+3]
    for e in range(8,n+1):
        m=np.arange(3,min(M,e-5)+1)
        if not len(m): continue
        s=e-m-5; q=B[s]-.5*((u[s]-(m+1+k))/sg)**2-np.log(sg*2.5066)+Z3[s]+(C[e-1]-C[s+4])+z[e-1]-3.; j=int(q.argmax())
        if q[j]>B[e] or e>M+5: B[e]=q[j]; P[e]=m[j]
    e=int(n-60+B[n-60:].argmax()); end=e; o=[]
    while e>M+5: m=P[e]; s=e-m-5; o.append((s,m)); e=s
    return B[end]/end*n,o[::-1]
if __name__=="__main__":
    a,b=at(.55),at(2.26); K=np.arange(-30,31)
    def run(u,l):
        w=norm(u); s=np.array([cutk(w,k)[0] for k in K]); j=int(s.argmax()); r=np.delete(s,[29,30,31]); print("%-10s best k %+d; k=0 stands %.1f sd over the mean of the wrong ones, rank %d; entries %d"%(l,K[j],(s[30]-r.mean())/r.std(),(s>s[30]).sum()+1,len(cutk(w,0)[1])),flush=True); return s
    s=run(v[a:b],"names 1"); print(np.round(s-s.mean()).astype(int)); run(v[a:b][::-1].copy(),"backwards")
    for t in (34,48,60,78,94,98,103,106,109,134): run(v[at(t):at(t)+b-a],"%d s"%t)
