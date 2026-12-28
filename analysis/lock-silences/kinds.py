"""Q4 of CHECKS.txt: which kinds of file look like LOCK's list?   python -I -B kinds.py WORKFOLDER LIST > kinds.txt      Windows of LOCK's length, first byte 0, written by search.py. Files under 208,626 bytes hold no whole window.
Kind: a file that begins as a Windows or Linux program does is a program, whatever its name; else by the ending of its name."""
import sys, json, collections, numpy as np
K={}
for k,v in dict(program=".exe .dll .so .ocx .cpl .drv .sys .scr .ax",library=".lib .a .obj .o",picture=".tga .bmp .dds .tif .tiff .ico .pcx",sound=".wav",video=".roq .avi",unreal=".uasset .umap .upk",package=".pak .pk4 .mst .msi .db .dat .bin .rcc",text=".txt .html .htm .xml .js .css .json .cfg .def .script .py .h .c .cpp .csv .tsv .md5anim .md5mesh .ase .lwo .map .proc .cm .aas48 .aas96",translation=".qm .mo",font=".ttf .otf .pfb",blend=".blend",model=".mesh .fbx .3ds .max .ms3d").items():
    for e in v.split(): K[e]=k
D=collections.defaultdict(list)
N=6322; part=20_000_000; lap=33*N+33; st=open(sys.argv[1]+"/stat.jsonl"); done={json.loads(l)["sha"] for l in open(sys.argv[1]+"/results.jsonl") if l.endswith("}\n") and l[0]=="{"}; bad=0; progs=set()
for row in open(sys.argv[2]):
    tag,size,h,p=row.rstrip("\n").split("\t"); size=int(size)
    if h[:16] not in done: break
    m=open(p,"rb").read(4); n=0
    for s in range(0,max(1,size-lap),part):
        z=min(size,s+part+lap)-s
        if z<150000 and s: continue
        n+=z//33//N
    for _ in range(n):
        t,e,*x=json.loads(st.readline()); bad+=t!=tag; D["program" if m[:2]==b"MZ" or m==b"\x7fELF" else "other" if K.get(e)=="program" else K.get(e,"other")].append(x); progs|={h} if m[:2]==b"MZ" or m==b"\x7fELF" else set()
print("rows that did not fit their file:",bad,"| programs:",len(progs))
print("LOCK: changes 0.023, silent 0.181, silences of 5 blocks and more 13, longest 349, longest gap without change 738"); r=[]
for k,x in sorted(D.items(),key=lambda t:-len(t[1])):
    a=np.array(x); ok=(a[:,0]>=.012)&(a[:,0]<=.028)&(a[:,1]>=.1)&(a[:,1]<=.28)&(a[:,2]>=7)&(a[:,2]<=26); q=lambda i:"/".join("%.3g"%v for v in np.percentile(a[:,i],[10,50,90])); r.append((ok.mean(),k,len(a),int(ok.sum()))); print(f"{k:12s} windows {len(a):6d} | changes {q(0)} | silent {q(1)} | silences 5+ {q(2)} | longest silence {q(3)} | longest gap {q(4)} | like LOCK {ok.sum()} ({ok.mean():.2%})")
r=sorted((x for x in r if x[2]>=100),reverse=True); print("kinds with 100 windows and more, best first:",[(k,"%.2f%%"%(100*s)) for s,k,_,_ in r[:4]],"| factor to the next: %.1f"%(r[0][0]/max(r[1][0],1e-9)))
