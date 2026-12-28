"""python open_tape.py DIR ... : the bytes of every Sinclair tape hit. In a true header the 18 bytes hold a type, ten signs of a name and three numbers. Run from the project folder."""
import sys,os,glob,json,subprocess,re,numpy as np;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import det,levels
src=open(det.__file__).read();src=src[src.index("def tapes("):];src=src[:src.index("    # Commodore")]
src=src.replace("if nb>=19 and","SEEN.append((by[:19].tolist(),int(x[18]) if nb>=19 else -1,q[:152]/P));\n            if nb>=19 and",1);SEEN=[];ns=dict(vars(det),SEEN=SEEN);exec(src,ns)
PAN={"L":"FL","R":"FR","D":"0.5*FL-0.5*FR"}
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d+"/*.json")):
        j=json.load(open(f))
        for k,v in j["best"].items():
            c,s,kd,h=k.split("|")
            if kd!="tape, Sinclair" or h!="HIT":continue
            s=float(s)
            for b in v:
                t=max(0,b[1]-(min(64,j["seconds"]) if c in"RD" else 0));x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(t),"-i",j["file"],"-t",str(24/s+1),"-af","pan=mono|c0="+PAN[c],"-ar","44100","-f","f32le","-"],capture_output=True).stdout,np.float32)
                y=x;q=4.
                while q>min(s,4):y=levels.half(y);q/=2
                R=11025*4/max(s,4) if s>4 else 11025.;SEEN.clear();ns["tapes"](y[:int(24*R)],R,[])
                for by,ch,w in SEEN:
                    if ch==0:print(os.path.basename(j["file"])[:24],c,f"x{s:g} at {t:.0f} s; bytes",*by,f"; {len(set(by))} different; lengths of the 152 bits, in lead waves: median {np.median(w):.2f}, 5-95 % {np.percentile(w,5):.2f}-{np.percentile(w,95):.2f}")
                if not any(c2==0 for _,c2,_ in SEEN):print(os.path.basename(j["file"])[:24],c,f"x{s:g} at {t:.0f} s; not found again")
