"""Q1 of CHECKS.txt: which input makes a decoder fall silent as LOCK's right channel does?
  python -I -B fill.py DOOM3.exe > fill.txt      40 pieces of the program, 60 of a filler, 40 of the program, through each decoder. The program is read as data, never run."""
import sys, io, struct, subprocess, collections, numpy as np, soundfile as sf
from scipy.signal import lfilter
A=np.fromfile(sys.argv[1],"u1"); F=160
def snd(b): return sf.read(io.BytesIO(b),format="RAW",subtype="GSM610",samplerate=8000,channels=1,dtype="int16")[0]
def wav(b):
    n=len(b)//65; f=struct.pack("<HHIIHHHH",0x31,1,8000,1625,65,0,2,320); q=b"WAVEfmt "+struct.pack("<I",len(f))+f+b"fact"+struct.pack("<II",4,n*320)+b"data"+struct.pack("<I",n*65)+b[:n*65]
    return sf.read(io.BytesIO(b"RIFF"+struct.pack("<I",len(q))+q),dtype="int16")[0]
def ff(b,c): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","quiet","-f","gsm","-c:a",c,"-i","-","-f","s16le","-"],input=b,capture_output=True).stdout,"<i2")
D={"libsndfile raw":snd,"libsndfile GSM in WAV":wav,"ffmpeg gsm":lambda b:ff(b,"gsm"),"ffmpeg libgsm":lambda b:ff(b,"libgsm")}
hp=lambda d:lfilter([1,-1],[1,-.9535],d.astype(float))
def strength(d): q=hp(d); q=q[:len(q)//F*F].reshape(-1,F); return np.sqrt((q*q).mean(1))
at=A[1000000:1000000+33*F*8]                                       # program bytes with a fair number of valid pieces
print("program bytes 1,000,000 to",1000000+len(at),"| pieces",len(at)//33,"| valid %.3f"%((at[::33]>>4==13).mean()))
for k,f in D.items():
    d=f(at.tobytes()); q=d[:len(d)//F*F].reshape(-1,F); print(f"(a) {k:22s} blocks {len(q)} | equal to the block before {(q[1:]==q[:-1]).all(1).mean() if len(q)>1 else 0:.3f}")
# a valid piece of the program that decodes to one unchanging height, and one that does not
pc=A[:len(A)//33*33].reshape(-1,33); ok=np.flatnonzero(pc[:,0]>>4==13); dec=snd(pc[ok].tobytes()).reshape(-1,F); flat=np.ptp(dec.astype(int),1)<33
print("DOOM3.exe from byte 0: valid pieces",len(ok),"| unchanging height",flat.sum(),"| their heights:",collections.Counter((dec[flat][:,0].astype(int)//1000*1000).tolist()).most_common(8))
fl=pc[ok[flat]]; fresh=[p for p in fl if np.ptp(snd(p.tobytes()*3).astype(int)[F:])<33]; print("of these, unchanging also when played alone from rest, three times:",len(fresh))
pre=at[:33*40].copy(); pre[33*39]=0xD5; post=at[33*40:33*80].copy(); post[0]=0xD5; fills=[(f"{v:02X} x 33",bytes([v])*33) for v in range(256)]+[("D0, then 00",b"\xd0"+b"\0"*32),("D0, then FF",b"\xd0"+b"\xff"*32),("DF, then FF",b"\xdf"+b"\xff"*32),("DF, then 00",b"\xdf"+b"\0"*32)]
if len(fl): fills+=[("program's flat piece x 60",fl[len(fl)//2].tobytes())]
for k,f in D.items():
    res=collections.defaultdict(list)
    for nm,p in fills:
        d=f(pre.tobytes()+p*60+post.tobytes()); e=strength(d); n=len(e); mid=np.median(e[1:39]) if n>40 else 0
        if n<100: res["output cut short: %d of 140 blocks"%n].append(nm); continue
        s=e<mid/100; run=s[40:100]; first=int(np.argmax(run)) if run.any() else -1; held=(d[41*F:100*F].reshape(-1,F)==d[40*F:41*F]).all()
        res["silent from filler block %d, %s"%(first,"to its end" if run[first:].all() else "with breaks") if run.any() else "no silence, one block held" if held else "no silence, "+("a steady pattern" if (d[60*F:99*F]==d[61*F:100*F]).all() else "changing sound")].append(nm)
    print("(b)",k)
    for q,l in res.items(): print("    ",q,"|",len(l),"fillers:",", ".join(l[:18])+(" ..." if len(l)>18 else ""))
# (b,c) flat pieces where they stand in the program: how do the silences begin, last and end?
d=snd(pc.tobytes()).reshape(-1,F).astype(int); v=pc[:,0]>>4==13; fz=np.ptp(d,1)<33; st=[i for i in np.flatnonzero(fz&v) if not fz[i-1]]; at1=ln=0; L=[]; end=0
for i in st:
    j=i
    while j<len(fz) and fz[j]: j+=1
    L.append(j-i); at1+=1; end+=j<len(fz) and bool(v[j])
print(f"(b,c) DOOM3.exe whole, from byte 0, libsndfile raw: {len(st)} silences, every one begins with a valid piece; {end} end with a valid piece | length in blocks, 50/90/100 of 100: {np.percentile(L,[50,90,100]).astype(int).tolist()} | lengths of 5 and more: {sum(x>=5 for x in L)} | silences that begin at an invalid piece: {int((fz[1:]&~fz[:-1]&~v[1:]).sum())}")
z=(pc==0).all(1); r=np.diff(np.r_[0,z.astype(int),0]); q=[(i,j) for i,j in zip(np.flatnonzero(r==1),np.flatnonzero(r==-1)) if j-i>=20]; print(f"runs of 20 and more pieces of nothing but 00 in DOOM3.exe: {len(q)}; silent all through {sum(fz[i:j].all() for i,j in q)}, a steady pattern all through {sum((~fz[i:j]).all() for i,j in q)}, changing {sum(fz[i:j].any() and not fz[i:j].all() for i,j in q)}")
d=snd(b"\0"*330+post.tobytes()); print("(end) libsndfile, 10 invalid pieces before the first valid one: heights",d[:1600].min(),d[:1600].max())
