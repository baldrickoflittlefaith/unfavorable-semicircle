"""Reads every unit as text (CHECKS.txt), with two shuffled copies of each, natural pictures and planted texts.
Run from the project folder:  python3 -B analysis/colour-text/read.py PIECES.so OUT.tsv PASSED.txt [real|natural|planted] [only units with this in the name]"""
import sys, time, zlib, glob, json, numpy as np
from lib import *; from units import with_columns
so,out,pas=sys.argv[1:4]; what=sys.argv[4] if len(sys.argv)>4 else "real"; only=sys.argv[5] if len(sys.argv)>5 else ""
X,L,H=engine(so,np.random.default_rng(11)); print("limits for E (rows: pieces of 128, 64, 32; columns: neighbours, 2, 3, 4 apart)\n",np.round(L[0],2),"\nleast number of different characters\n",L[1],"\nlargest share of one character\n",np.round(L[2],2))
def natural():
    from PIL import Image
    import matplotlib, sklearn, os
    P=[os.path.dirname(matplotlib.__file__)+"/mpl-data/sample_data/grace_hopper.jpg"]+[os.path.dirname(sklearn.__file__)+"/datasets/images/"+k for k in ("china.jpg","flower.jpg")]+["/usr/share/doc/ImageMagick-7/www/image/convex-hull-barn.jpg","/usr/share/sddm/themes/maldives/background.jpg"]
    for p in P:
        if not os.path.exists(p): print("not there:",os.path.basename(p)); continue
        im=Image.open(p).convert("RGB"); f=769/max(im.size); im=im.resize((round(im.width*f),round(im.height*f)),Image.LANCZOS); a=np.asarray(im); n=os.path.basename(p)
        yield "photograph/"+n,"%d x %d, rows"%im.size,a.reshape(-1,3),None; yield "photograph/"+n,"%d x %d, columns"%im.size,a.transpose(1,0,2).reshape(-1,3),None
        for i in (0,1): yield "photograph/"+n,"every second row, %d"%i,a[i::2].reshape(-1,3),None
        q=np.asarray(im.quantize(16,dither=Image.Dither.FLOYDSTEINBERG).convert("RGB")); yield "photograph/"+n,"16 colours, dithered",q.reshape(-1,3),None
def planted():
    "held-out wiki text written into colours by this project"
    from units import r,O,first,S
    g=np.random.default_rng(3); h=np.frombuffer(H,np.uint8).astype(int); G=r(O+"golden.rgb").reshape(769,769,3); base=G[1:376:2,1:384:2].reshape(-1,3).astype(int); F=np.concatenate([first(r(S+f"fond-{i}.rgb"),4)[:5700] for i in range(8)]).astype(int)
    e=lambda a,s=1.: np.clip(np.rint(a+g.normal(0,s,a.shape)),0,255).astype(np.uint8)
    for nm,b in (("GOLDEN's top left grid",base),("FOND",F)):
        n=len(b); t=h[5000:5000+4*n]
        def put(where,ch,val): a=b.copy(); a[where,ch]=val; return a
        A=np.arange(n)
        yield nm,"halves in red and blue, all",e(np.stack([(t[:n]>>4)*16,b[:,1],(t[:n]&15)*16],1)),None
        m=A%3==1; a=b.copy(); a[m,0]=(t[:m.sum()]>>4)*16; a[m,2]=(t[:m.sum()]&15)*16; yield nm,"halves, every 3rd value only",e(a),None
        yield nm,"halves, only every 4th character of the text",e(np.stack([(t[::4][:n]>>4)*16,b[:,1],(t[::4][:n]&15)*16],1)),None
        a=b.copy(); s=n//2; a[s:s+600,0]=(t[:600]>>4)*16; a[s:s+600,2]=(t[:600]&15)*16; yield nm,"halves, 600 characters in the middle",e(a),None
        a=b.copy(); a[s:s+200,0]=(t[:200]>>4)*16; a[s:s+200,2]=(t[:200]&15)*16; yield nm,"halves, 200 characters in the middle",e(a),None
        ls=[bytes(x).ljust(80) for x in bytes(t[:4*n].astype(np.uint8)).replace(b"\n",b" ").split(b". ") for x in [x[:60]]]; pg=np.frombuffer(b"".join(ls),np.uint8)[:n].astype(int); pg=np.where(pg==32,0,pg); yield nm,"halves, lines of 80 with blanks as 0",e(np.stack([(pg>>4)*16,b[:len(pg),1],(pg&15)*16],1)),None
        for s in (0,.3,.6,1): yield nm,"whole byte in green, error %.1f"%s,e(put(A,1,t[:n]),s),None
        bits=np.unpackbits(t[:n//8].astype(np.uint8)); a=b.copy(); a[:len(bits)]=(bits*255)[:,None]; yield nm,"one bit a value, black and white",e(a),None
        q=np.stack([t[:n//4]>>6,t[:n//4]>>4&3,t[:n//4]>>2&3,t[:n//4]&3],1).ravel(); a=b.copy(); a[:len(q),1]=q*64+32; yield nm,"two bits a value in green",e(a),None
        yield nm,"halves in red and blue, backwards",e(np.stack([(t[:n]>>4)*16,b[:,1],(t[:n]&15)*16],1))[::-1],None
src=dict(real=with_columns,natural=natural,planted=planted)[what]; f=open(out,"w"); g=open(pas,"w"); n=0; t0=time.time(); nr=0
f.write("video\tunit\tcopy\tvalues\tworse half passing\treading\teven\todd\tpieces\tmargin of the best piece\tits reading\told score\tits reading\tmost printable\tits reading\treadings that pass twice\trows with even lines\tshort marks\n")
way=lambda q,N:N[q["read"]]+["",", resting value as a space",", resting value left out"][q["ver"]]+(", every %d from %d"%(q["stride"],q["off"]) if q["stride"]>1 else "")+(", backwards" if q["dir"] else "")+(", as every %d. character"%q["table"] if q["table"]>1 else "")
for v,u,a,m in src():
    if only and only not in v: continue
    rng=np.random.default_rng(zlib.crc32((v+u).encode())); N=len(a); i=np.arange(N)
    A=np.argsort(i//1024+rng.random(N)*.999,kind="stable"); nb=N//8; B=(rng.permutation(nb)[:,None]*8+np.arange(8)).ravel()
    first=None
    for c,ix in (("itself",i),("A",A),("B",B)):
        x=a[ix]; mm=None if m is None else m[ix]; q=score(X,x,mm); M=marks(X,x,mm); b=q["best"]; w=q["margin"]; nr=len(q["names"])
        f.write("\t".join(map(str,(v,u,c,N,"%.3f"%b["share"],way(b,q["names"]) if b["share"]>0 else "-",b["even"],b["odd"],b["np"],"%.2f"%w["margin"],way(w,q["names"]) if w["margin"]>-90 else "-","%.3f"%q["old"][0],q["old"][1],"%.3f"%q["printable"][0],q["printable"][1],q["nrec"],"; ".join("%s: %d ends, %d apart, %.2f"%(k,l[0],l[1],l[2]) for k,l in q["lines"][:4]) or "-",("%d: "%len(M)+", ".join(repr(k[1])+(" backwards" if k[2] else "") for k in M[:4])) if M else "-")))+"\n"); f.flush()
        if c=="itself": first=(x,mm,q)
        if c=="A" and first[2]["nrec"]:      # mark 2 for the readings of the video itself
            x0,m0,q0=first; At={(r["read"],r["ver"],r["stride"],r["off"],r["dir"],r["table"]):r for r in q["recs"]}
            for k in sorted(q0["recs"],key=lambda r:(-r["share"],r["table"]))[:12]:
                j=At.get((k["read"],k["ver"],k["stride"],k["off"],k["dir"],k["table"])); ca=j["even"]+j["odd"] if j else 0; big=k["share"]>=.25 or k["np"]<8; four=min(k["even"],k["odd"])>=4 and k["even"]+k["odd"]>=4*max(ca,1)
                if not(big or four): continue
                z=gain(X,x0,x,m0,mm,k,q0["names"]); ok=(big and z[0]>=.05 and z[1]>=5) or (not big and four)
                g.write("%s %s | %s | %s: %d even and %d odd of %d pass, %d in copy A; E %.2f, above copy A by %.2f, %.1f standard errors\n"%("MARK 2 MET" if ok else "mark 2 not met",v,u,way(k,q0["names"]),k["even"],k["odd"],k["np"],ca,z[2],z[0],z[1]))
        if q["nrec"]:
            R=sorted(q["recs"],key=lambda r:(-r["share"],-r["margin"])); g.write(f"== {v} | {u} | {c} | {q['nrec']} readings pass in an even and an odd piece\n")
            for k in R[:6 if c=="itself" else 2]:
                T,W=text(x,mm,k,q["names"]); g.write("  %.3f even %d odd %d of %d, margin %.2f | %s\n     first  %s\n     best   %s\n"%(k["share"],k["even"],k["odd"],k["np"],k["margin"],way(k,q["names"]),show(T,W,k["first"],k["dir"]),show(T,W,k["bestpiece"],k["dir"])))
            g.flush()
        n+=1
import ctypes; print(n,"copies read,",nr,"rows of characters a unit; readings scored:",ctypes.c_longlong.in_dll(X,"ROWS").value,"; pieces of text looked at:",ctypes.c_longlong.in_dll(X,"PIECES").value,"; %.0f minutes"%((time.time()-t0)/60))
