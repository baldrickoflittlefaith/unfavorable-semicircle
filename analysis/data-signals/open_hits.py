"""python open_hits.py REALDIR OWNDIR DIR ... : opens the hits.
Start/stop: how many readings (bits, parity, side) pass, and how many data bits are "frozen" (the same in 85 % of the characters or more) in the best 5-bit reading. A message uses all its bits; a plain beat or buzz does not.
Morse: share of signs that are E, T, I, A, N or M, the ones that random pulses give, and of the commonest sign; in a sample recording beside them.
survey.py gives moments 64 seconds too late for the right channel and for left minus right; this is put right here."""
import sys,json,glob,os,subprocess,re,types,numpy as np;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import det,levels
from scipy.signal import resample_poly
LOG=[]
src=open(H+"/det.py").read();a="                            if best is None or sc>best[0]:best="
b="                        if bs and len({c[1]"
assert src.count(b)==1;src=src.replace(b,"                        if bs and bs[0]>=20:LOG.append((bs[0],n,par,sp,inv,1/T/(1+d),round(q,2),[c[1] for c in g2[bs[1]:bs[2]] if c[2]]))\n"+b);m=types.ModuleType("d");m.LOG=LOG;exec(src,m.__dict__)
def read(f,ss,t,c):
    x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(ss),"-i",f,"-t",str(t),"-ac","2","-ar","44100","-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2);return {"L":x[:,0],"R":x[:,1],"D":x[:,0]-x[:,1]}[c]
p0=lambda c:(c<128).mean()>.5
def ways(x,sp,name):
    y=x;k=4.
    while k>min(sp,4):y=levels.half(y);k/=2
    R=11025*4/max(sp,4) if sp>4 else 11025.;LOG.clear();m.analyse(y[:int(24*R)],R,True);w={(v[1],v[2],v[4]) for v in LOG};nb=5 if any(v[1]==5 for v in LOG) else 8 if any(v[1]==8 for v in LOG) else 7;five=[v for v in LOG if v[1]==nb]
    if not five:print(f"{name}\tspeed {sp:g}\tread again from this moment: no stretch passes");return
    v=max(five,key=lambda v:v[0]);c=np.array(v[7]);p=((c[:,None]>>np.arange(nb))&1).mean(0);u=len(set(c.tolist()));t="".join(det.ITA[0][q] if nb==5 else chr((q if p[-1]<.5 or nb==7 else 255-q)&127) for q in c.tolist() if nb!=5 or q not in(27,31));t="".join("_" if ord(q)<32 else q for q in t)
    print(f"{name}\tspeed {sp:g}\tpasses in {len(w)} of 14 readings\tframes at {v[5]:.1f} a second, clock {v[6]}\tdata bits up in {' '.join('%3d'%round(100*a) for a in p)} %: {int((np.abs(p-.5)>=.35).sum())} of {nb} frozen\t{u} different in {len(c)}\t{t[:60]!r}")
real,own=sys.argv[1:3]
for n in("rtty1","rtty2"):ways(read(glob.glob(f"{real}/{n}/a.*")[0],0,24,"L"),1,"real recording "+n)
for f in glob.glob(own+"/ours__modem_300*"):ways(np.load(f),1,"ours, 300 baud")
rng=np.random.default_rng(2);mo=[]
for d in sys.argv[3:]:
    for f in sorted(glob.glob(d+"/*.json")):
        j=json.load(open(f));nm=j["file"].split("/")[-1].replace("♐","")[:28]
        for k,v in j["best"].items():
            c,s,kd,h=k.split("|")
            if h!="HIT":continue
            if kd=="start/stop":
                for q,t,dd in v[:3]:ways(read(j["file"],t-(min(64,j["seconds"]) if c in"RD" else 0),24/float(s)+.1,c),float(s),f"{nm} {c} at {t:g} s")
            if kd=="Morse":
                for q,t,dd in v:
                    tx=re.sub(r"[ '#]","",dd.split(": ",1)[1]);mo.append((sum(x in "ETIANM" for x in tx)/max(1,len(tx)),nm,t,dd[:30],round(max(tx.count(x) for x in set(tx))/max(1,len(tx)),2),tx[:50]))
def share(t):t=t.replace(" ","");return sum(x in "ETIANM" for x in t)/len(t)
print("\nMorse: share of E T I A N M.  Real sample morse2 (Bible text):",round(share("ONTHELORDSDAYIWASINTHESPIRITANDIHEARDBEHINDMEALOUDVOICELIKEATRUMPET"),2))
b=np.array([v[0] for v in mo]);print(len(b),"stored hits: lowest, median, highest",np.round([b.min(),np.median(b),b.max()],2));[print("  lowest:",round(v[0],2),*v[1:]) for v in sorted(mo)[:8]]
