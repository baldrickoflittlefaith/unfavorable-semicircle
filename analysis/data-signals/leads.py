"""python leads.py DIR ... : the best leads of each kind but Morse and two phases, and everything found in the sounds that people likened to data"""
import sys,json,glob
J=[json.load(open(f)) for d in sys.argv[1:] for f in sorted(glob.glob(d+"/*.json"))];nm=lambda j:j["file"].split("/")[-1].replace("♐","")[:34]
for kd in("touch tones","tone pair","picture by pitch","many tones","QPSK31","PSK31","tape, Sinclair","tape, Commodore","slow-scan TV","answer tone with phase turns","waves of two lengths"):
    v=sorted([(b[0],nm(j),k.split("|")[0],k.split("|")[1],b[1],b[2][:170]) for j in J for k,x in j["best"].items() if k.split("|")[2]==kd and k.endswith("lead") for b in x],key=lambda t:-t[0]);print(f"\n{kd}: {len({q[1] for q in v})} files");seen=set()
    for q in v:
        if q[1] not in seen and len(seen)<7:seen.add(q[1]);print("  ",*q)
print("\nNAMED SOUNDS")
for w in("HULL","ZUFCHO","NODE","WINGSET","SQEN","RESQEN","RELOCK","BROAD","GOLDEN","BRILL 49999","BRINE"):
    for j in J:
        n=nm(j)
        if n.upper().startswith(w):print("  ",n,f"{j['sound']:.0f} s with sound","; ".join(f"{q[0]} x{q[1]} {q[2]} {q[3]}: {c}" for q,c in((k.split("|"),c) for k,c in j["count"].items())) or "nothing")
