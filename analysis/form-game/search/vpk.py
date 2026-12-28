"""Read the contents lists of game packages (.vpk 'dir' files) named in vpks.txt: file name and size only."""
import struct,sys
exec(open("arc.py").read().split("if __name__")[0])
T={"A 34":11884496,"B 46":8039696,"C 47":8215600,"D 51":8914800}
def names(d):
    sig,ver,tl=struct.unpack("<III",d[:12]); assert sig==0x55aa1234; p=12 if ver==1 else 28; e=p+tl
    def s():
        nonlocal p; q=d.index(b"\0",p); r=d[p:q].decode("latin1"); p=q+1; return r
    while p<e:
        x=s()
        if not x: break
        while 1:
            f=s()
            if not f: break
            while 1:
                n=s()
                if not n: break
                crc,pre,ai,off,ln,t=struct.unpack("<IHHIIH",d[p:p+18]); p+=18+pre; yield f+"/"+n+"."+x,ln+pre
seen=set(); tot=tv=k=0
L=sorted((l.rstrip("\n").split("\t") for l in open("vpks.txt")),key=lambda l:int(l[3]))
import re
for i,a,p,z,u in L:
    z=int(z); b=p.split("/")[-1]
    if (b,z) in seen or z>9e6 or z<2000 or re.search("sound|_vo_",b): continue
    seen.add((b,z))
    if NET[0]>6e7: print("limit"); break
    try: d=get("https:"+u if u.startswith("//") else u,60); N=list(names(d))
    except Exception as e: print("fail",b,z,str(e)[:50],flush=True); continue
    v=[(n,s) for n,s in N if n.lower().endswith(".vtf")]; h=[(q,n,s) for n,s in v for q,t in T.items() if 24<=s-t<=600]; k+=1; tot+=len(N); tv+=len(v); print(i[:40],b,"files",len(N),"vtf",len(v),h,flush=True)
print("packages",k,"files",tot,"vtf",tv,"bytes",NET[0])
