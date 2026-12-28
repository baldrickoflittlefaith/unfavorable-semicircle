"H: one random number for all three colours, or three? Also: the 2 x 2 grid, by panel."
from neigh import *
r=np.random.default_rng(9)
def h(m,s):
    A=B=C=0
    for i in range(3):
        for j in range(3):
            if i==j: continue
            z=s[...,i]-s[...,j]>=.1; A+=(~m[z][:,i]&m[z][:,j]).sum(); B+=(((1-s[...,i])*s[...,j])[z]).sum(); C+=z.sum()
    return (A/C,B/C,int(C)) if C>300 else None
for k,a in P.items():
    m=dots(a)[...,:3]>0;s=np.clip(smooth(m,4.),0,1);x=h(m,s)
    if x is None: print(k,"colours too alike to tell"); continue
    y=h(s>r.random(s.shape[:2])[...,None],s); z=h(s>r.random(s.shape),s)
    print("%-22s weaker on, stronger off: real %.3f | made with one number %.3f | with three %.3f (formula %.3f) | places %d"%(k,x[0],y[0],z[0],x[1],x[2]))
print("\n2 x 2 grid: share lit at the four places, and how far from even (chi-square, 3 degrees; 95% under 7.8)")
for k,a in P.items():
    m=dots(a)[...,3];s=np.clip(smooth(m[...,None],4.)[...,0],0,1); L=[];c=0
    for i in (0,1):
        for j in (0,1): o=m[i::2,j::2];e=s[i::2,j::2]; L.append(round(float(o.mean()),3)); c+=(o.sum()-e.sum())**2/(e*(1-e)).sum()
    print("%-22s"%k,L,"%.1f"%c)
print("\nGOLDEN: commonest colours at the (odd, odd) places and elsewhere, % of places")
for k in list(P)[:5]:
    a=P[k];M=np.zeros(a.shape[:2],bool);M[1::2,1::2]=1
    for n,q in (("odd,odd",a[M]),("elsewhere",a[~M])):
        u,c=np.unique(q,axis=0,return_counts=True);o=np.argsort(-c)[:10];print("  ",k,n," ".join("%d,%d,%d:%.2f"%(*u[i],100*c[i]/len(q)) for i in o))
