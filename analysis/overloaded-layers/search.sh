# bash search.sh WORK LIST PYTHON TORCHPYTHON (from the project folder) : RAPID's second sound in the other soundtracks. LIST as for analysis/loops/
W=$1; D=analysis/overloaded-layers; export LOOPS=$W/lw OMP_NUM_THREADS=2; mkdir -p $W/lw
nice $3 -B - $W <<'P'
import sys,numpy as np
W=sys.argv[1]+"/"; SR=44100; x=np.memmap(W+"rapid.s16","i2","r")[int(.034*SR):int(51.69*SR)]/32768.; i=int(.034*SR); a=np.load(W+"RAPID_start.npy")[3]; b=np.load(W+"RAPID_end.npy")[3]; x[:len(a)]=.94*a; k=int(51.15*SR)-i; x[k:k+len(b)]=.94*b[:len(x)-k]; x.astype("f4").tofile(W+"rapid2.f32")
P
awk -F'\t' '($2>=20&&$2<=4200)||tolower($5)~/rapid/' $2 > $W/lw/list.tsv; nice $3 -B analysis/loops/prep.py $W/lw/list.tsv
Q=1,48/44.1,.5,2 nice $4 -B analysis/jalvinsach-layers/known_waves.py $W/rapid2.f32 list.tsv $W/wave_rapid.tsv > $W/search.log 2>&1
nice $3 -B - $W > $D/search.txt <<'P'
import sys,collections
W=sys.argv[1]+"/"; nm={l.split("\t")[0]:l.rstrip("\n").split("\t")[4].split("/")[-1][:40] for l in open(W+"lw/list.tsv")}; R=[l.rstrip("\n").split("\t") for l in open(W+"wave_rapid.tsv") if l[0]!="#"]; print("RAPID's second sound: %d soundtracks compared"%len({r[0] for r in R})); by=collections.defaultdict(list); [by[r[2],r[3]].append(r) for r in R]
for (s,q),v in sorted(by.items()):
    own=[r for r in v if "RAPID" in nm[r[0]] and r[5]=="0"]; v=[r for r in v if "RAPID" not in nm[r[0]]]; b=max(abs(float(r[6])) for r in v if r[5]=="1"); f=sorted((r for r in v if r[5]=="0"),key=lambda r:-abs(float(r[6]))); print("  range %s, slowed by %s: highest %.3f (%s at %.1f s), next %.3f; backwards highest %.3f; pieces over 1.3 times that: %d; RAPID itself %.3f"%(s[0],q,abs(float(f[0][6])),nm[f[0][0]],float(f[0][7]),abs(float(f[1][6])),b,sum(abs(float(r[6]))>1.3*b for r in f),max([abs(float(r[6])) for r in own] or [0])))
P
