import numpy as np,sys,hashlib,collections
S=sys.argv[1]; H=lambda d:[hashlib.md5(d["snd"][d["off"][i]:d["off"][i+1]].tobytes()).hexdigest() for i in range(len(d["n"]))]
c=np.load(S+"/cab.npz");m=np.load(S+"/mul.npz");hc=H(c)
class X(dict):pass
mm={k:m[k] for k in m.files};hm=H(mm); cc=collections.Counter(hc).most_common(); name={k:chr(65+i) for i,(k,v) in enumerate(cc)}
C=collections.Counter(hm);print(len(C),"distinct in MUL; shared",sum(k in name for k in C)); 
for k,v in C.most_common(30): i=hm.index(k);print(name.get(k,"?"),k[:6],v,mm["n"][i],(mm["off"][i+1]-mm["off"][i])/16000)
im=mm["img"].astype(int);bg=np.median(im,(1,2));B=collections.Counter(map(tuple,bg.astype(int).tolist()));print(len(B),B.most_common(60))
np.savez(S+"/meta.npz",mn=mm["n"],mh=hm,mbg=bg,mid=mm["id"],cn=c["n"],ch=hc,cid=c["id"],cbg=np.median(c["img"],(1,2)))
np.savez(S+"/mulimg.npz",n=mm["n"],img=mm["img"])
