"""L1: two pictures, one with two tints, or two fields?  python -B loyal_kind.py > loyal_kind.txt"""
from loyal_lib import *
rng=np.random.default_rng(31); P={k:v for k,v in {**held(),**docs()}.items() if min(v.shape[:2])>=128 and "LOYAL" not in k.upper()}; t=like(Q); print("held pictures used for the made cases:",len(P)); print("top left: share at 0 or 255 %.3f, rows one apart %.3f, two apart %.3f"%tuple(t),flush=True)
hq,lq=shared(Q); print("top left: H by fineness",np.round(hq,3),"mean %.3f; luck"%hq.mean(),np.round(lq,3),"mean %.3f"%lq.mean(),flush=True)
C={}
for kind in ("two","tints","fields"):
    C[kind]=[]; tried=0; no=np.zeros(3,int)
    while len(C[kind])<60 and tried<6000:
        a,_,_,k=make(kind,P,rng); tried+=1; m=np.abs(like(a)-t)<=.1; no+=~m
        if m.all(): h,l=shared(a); C[kind].append((h.mean(),l.mean(),*h,*like(a)))
    v=np.array(C[kind]).reshape(-1,10); C[kind]=v
    print("%-6s kept %d of %d tried (failed clipping, one apart, two apart: %s)"%(kind,len(v),tried,no.tolist()),end="; ")
    if len(v): print("H 5%%, median, 95%%: %s; luck median %.3f; by fineness (median) %s; made cases' likeness %s"%(np.round(np.quantile(v[:,0],[.05,.5,.95]),3).tolist(),np.median(v[:,1]),np.round(np.median(v[:,2:7],0),2).tolist(),np.round(np.median(v[:,7:],0),2).tolist()),flush=True)
    else: print(flush=True)
if all(len(v)>=10 for v in C.values()):
    a=C["two"][:,0]; b=np.r_[C["tints"][:,0],C["fields"][:,0]]; lim=(np.median(a[::2])+np.median(b[::2]))/2; ok=np.r_[a[1::2]<lim,b[1::2]>=lim]; bal=((a[1::2]<lim).mean()+(b[1::2]>=lim).mean())/2
    print("limit %.3f; other half rightly placed: %.2f (two pictures %.2f, one picture %.2f, evenly weighted %.2f)"%(lim,ok.mean(),(a[1::2]<lim).mean(),(b[1::2]>=lim).mean(),bal))
    h=hq.mean(); print("top left %.3f: share of two pictures as high %.3f, of tints as low %.3f, of fields as low %.3f"%(h,(a>=h).mean(),(C["tints"][:,0]<=h).mean(),(C["fields"][:,0]<=h).mean()))
