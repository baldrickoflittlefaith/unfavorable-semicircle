"""The prediction of the count: one scale, whole steps. python -B count_fit.py"""
from values import *; rng=np.random.default_rng(5)
sg=lambda n:((n+128)%256)-128
def fit(h,steps=np.arange(.2,3.001,.02),n0s=np.arange(0,256,1)):
    "heights h = g*signed(n0+step*i)+c ; share of the change explained, for every step and start"
    i=np.arange(len(h)); out=[]
    for s in steps:
        M=sg(n0s[:,None]+s*i[None]).astype(float); M-=M.mean(1,keepdims=True); d=h-h.mean(); r=(M@d)/np.sqrt((M*M).sum(1)*(d@d)); j=int(r.argmax()); g=(M[j]@d)/(M[j]@M[j]); out.append((float(r[j]**2),round(float(s),3),int(n0s[j]),float(g)))
    return sorted(out,reverse=True)
if __name__=="__main__":
    y=np.load(W/"sample.npy"); F=375.84; n=int(.89*F); A=read(y,FS,32*F,0,n*32,2300).reshape(n,32); base=np.median(A[:,[9,10,11,12,13,14,15,16,17,25,26,27,28,29,30]],1); a,b=A[:,5]-base,A[:,21]-base
    h=a[94:196]; r=fit(h); print("FIRST PART, rows 94 to 195 (102 rows), best steps:",["%.2f a row, first number %d: %.3f (scale %.5f)"%(q[1],q[2],q[0],q[3]) for q in r[:4]]); g=next(q for q in r if q[1]==1)[3]; print("   step 1.00: %.3f; best with a step under .9 or over 1.1: %.3f; the same rows in another order (best of 50): %.3f"%(next(q[0] for q in r if q[1]==1),max(q[0] for q in r if abs(q[1]-1)>.1),max(fit(h[rng.permutation(len(h))],steps=[1.])[0][0] for _ in range(50))))
    i=np.arange(94,192); s=np.polyfit(i,a[94:192],1)[0]; print("   slope before the jump, with the jump (rows 189-191 to 193-195) taken as 256: %.3f a row"%(s*256/(a[189:192].mean()-a[193:196].mean()+4*s)))
    print("   error of one number: %.1f"%(np.std(h-g*sg(next(q for q in r if q[1]==1)[2]+np.arange(102)))/g))
    e=np.stack([a,b],1); q=e/g; c=np.median(q[300:]); q=q-c; np.save(W/"numbers.npy",q); u=q[198:262].ravel(); k=np.arange(len(u)); print("SECOND PART, rows 198 to 261, both columns, same scale: slope %.3f for every four values; first %.0f last %.0f; the two columns differ by %.1f in the middle case"%(np.polyfit(k,u,1)[0],u[:6].mean(),u[-6:].mean(),np.median(q[198:262,1]-q[198:262,0])))
    v=q[262:289].ravel(); print("AFTER THE JUMP, rows 262 to 288, as 0 to 255 (values between -25 and 25 are written as .):"," ".join("." if abs(z)<25 else "%d"%(round(z)%256) for z in v)); w=np.array([round(z)%256 for z in v if z<-25]); print("   of %d steps between them %d go up, middle step %.1f; first five %.0f, last five %.0f"%(len(w)-1,(np.diff(w)>0).sum(),np.median(np.diff(w)),w[:5].mean(),w[-5:].mean()))
