"Where is BROTHER's link between rows? python -B analysis/sn-dithering/rows.py"
from load import *
from family import *
def go(n,m):
    d=m-sm(m,4.);v=d.var();print("==",n)
    for k in (1,2,3):
        for t,q in (("down, by upper row",(d[k:]*d[:-k]).mean(1)/v),("across, by left column",(d[:,k:]*d[:,:-k]).mean(0)/v)):
            nn=100**-.5;print(f"  {k} {t}: mean {q.mean():.3f}, spread {q.std():.3f} (independent: {nn:.2f}); even {q[::2].mean():.3f} odd {q[1::2].mean():.3f}; share above 0 {np.mean(q>0):.2f}; highest {[(int(i),round(float(q[i]),2)) for i in np.argsort(-q)[:6]]}")
        q=(d[k:]*d[:-k]).mean(0)/v;print(f"  {k} down, by column: mean {q.mean():.3f}, spread {q.std():.3f}; share above 0 {np.mean(q>0):.2f}")
r=S["BROTHER"]["red"];m=(r==19).astype(np.float32);go("BROTHER",m)
go("random dots made from it",(np.random.default_rng(1).random(m.shape)<sm(m,2.5)).astype(np.float32))
print("runs of one shade going down / across, inside the dotted parts (smooth share 0.3 to 0.7): length: count")
e=sm(m,2.5);ok=(e>.3)&(e<.7)
def runs(m,ok):
    c=np.zeros(12,int)
    for a,o in zip(m,ok):
        i=0
        while i<len(a):
            j=i
            while j<len(a) and a[j]==a[i]:j+=1
            if o[max(i-1,0):j+1].all() and i>0 and j<len(a):c[min(j-i,11)]+=1
            i=j
    return c[1:]
for t,x in (("real",m),("random",(np.random.default_rng(2).random(m.shape)<e).astype(np.float32))):print("  ",t,"down",runs(x.T,ok.T),"across",runs(x,ok))
