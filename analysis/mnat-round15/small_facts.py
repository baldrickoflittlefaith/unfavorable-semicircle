"""Small facts from mnat's list.   PY -B analysis/mnat-round15/small_facts.py CREM-FILE ... > analysis/mnat-round15/small_facts.txt    (marks in CHECKS.txt, 8)"""
import sys,os,glob,re,subprocess,tempfile,numpy as np; from scipy.spatial import ConvexHull
def run(*a): return subprocess.run(a,capture_output=True,text=True,stdin=subprocess.DEVNULL).stdout
def top(p):
    "the outermost elements of the file and the bytes that belong to none"
    b=open(p,"rb").read(); i=0; o=[]
    if b[4:8]==b"ftyp":
        while i+8<=len(b):
            n=int.from_bytes(b[i:i+4],"big"); t=b[i+4:i+8]; n=int.from_bytes(b[i+8:i+16],"big") if n==1 else n
            if n<8 or i+n>len(b) or t not in(b"ftyp",b"moov",b"mdat",b"free",b"skip",b"udta",b"uuid",b"sidx",b"moof"): break
            o.append((t.decode(),n)); i+=n
    else:
        def num(i,keep): l=9-b[i].bit_length(); v=int.from_bytes(b[i:i+l],"big"); return (v if keep else v&((1<<7*l)-1)),i+l
        def walk(i,end,d):
            while i<end:
                if b[i]==0: return i
                k,j=num(i,1); n,j=num(j,0); known={0x1A45DFA3:"head",0x18538067:"segment",0x1F43B675:"cluster",0x1C53BB6B:"cues",0x1549A966:"info",0x1654AE6B:"tracks",0x114D9B74:"seek",0xEC:"void",0x1254C367:"tags"}
                if k not in known: return i
                o.append((known[k],n)); i=walk(j,min(j+n,len(b)),1) if known[k]=="segment" else j+n
            return i
        i=walk(0,len(b),0)
    return len(b),i,{k:sum(n for t,n in o if t==k) for k in dict.fromkeys(t for t,_ in o)}
print("(a) bytes outside the container's elements")
for p in sys.argv[1:]:
    n,i,o=top(p); q=[int(x) for x in re.findall(r"\d+",run("ffprobe","-v","error","-show_entries","packet=size","-of","csv=p=0",p))]; ends=re.findall(r"[\d.]+",run("ffprobe","-v","error","-show_entries","stream=duration:format=duration","-of","csv=p=0",p)); print(f"  {os.path.basename(p)}: {n} bytes, elements end at {i}, left over {n-i}; {len(q)} packets with {sum(q)} bytes; elements {o}; lengths {ends}")
    with tempfile.NamedTemporaryFile(suffix=os.path.splitext(p)[1]) as f: f.write(open(p,"rb").read()+b"\0"*3+b"hidden text "*8+b"."); f.flush(); m,j,_=top(f.name); print(f"     control with 100 bytes added: left over {m-j}")
print("(b) length of the sound, seconds")
for s,l in(("BROTHER","stabilitory-newing-BROTHER"),("BELT","stabilitory-newing-BELT")):
    d={}
    for p in glob.glob(l+"/*"):
        n=int(re.search(s+r" (\d+)",p)[1]); a=[]
        for t in("a","v"): x=[float(v) for v in re.findall(r"[\d.]+",run("ffprobe","-v","error","-select_streams",t,"-show_entries","packet=pts_time","-of","csv=p=0",p))]; a.append(round(max(x),2) if x else None)
        d[n]=a
    k=sorted(d); print(f"  {s}: last packet of sound: {min(d[i][0] for i in k)} to {max(d[i][0] for i in k)}, the last video {d[k[-1]][0]}; last frame: {min(d[i][1] for i in k)} to {max(d[i][1] for i in k)}, the last video {d[k[-1]][1]}",flush=True)
print("(c) MOTH and DIAGONAL pressed flat")
rd=lambda n:np.fromfile(f"viewer/composites/{n}.rgb",np.uint8).reshape(-1,3).astype(float)
def fill(P2):
    "area of the convex outline over that of the smallest slanted square around it"
    P2=P2-P2.mean(0); H=P2[ConvexHull(P2).vertices]; e=np.roll(H,-1,0)-H; e=e/np.linalg.norm(e,axis=1)[:,None]; nrm=np.stack([-e[:,1],e[:,0]],1); w=np.ptp(H@nrm.T,axis=0); s=np.abs(np.outer(e[:,0],e[:,1])-np.outer(e[:,1],e[:,0])); A=np.where(s>.05,w[:,None]*w[None]/np.maximum(s,1e-9),np.inf); return ConvexHull(H).volume/A.min()
g=np.random.default_rng(0)
for n in("series/moth-0","one-offs/diagonal","one-offs/stem","one-offs/cullet"):
    P=rd(n); P=P[(np.abs(P-np.median(P,0))<=np.quantile(np.abs(P-np.median(P,0)),.999,axis=0)).all(1)]; C=P-P.mean(0); w,v=np.linalg.eigh(np.cov(C.T)); Q=C[g.permutation(len(C))[:6000]]; f=[]
    for _ in range(2000): d=np.linalg.qr(g.normal(size=(3,3)))[0]; f.append(fill(Q@d[:,:2]))
    print(f"  {n}: spread across its flattest direction {w[0]**.5:.2f} levels, along the others {w[1]**.5:.1f} and {w[2]**.5:.1f}; tilt of the flattest direction from blue {np.degrees(np.arccos(abs(v[2,0]))):.2f} degrees; fill of a slanted square: flat side {fill(Q@v[:,1:]):.3f}, best of 2,000 directions {max(f):.3f}",flush=True)
