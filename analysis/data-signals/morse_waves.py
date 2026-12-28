"""python morse_waves.py DIR ... : how many waves of its own tone fit in one dot of each stored Morse hit. Keying needs a tone longer than a few waves; below two waves a dot, the "dots" are the waves of a low sound themselves."""
import sys,json,glob,re
v=[]
for d in sys.argv[1:]:
    for f in glob.glob(d+"/*.json"):
        j=json.load(open(f))
        for k,x in j["best"].items():
            if k.endswith("Morse|HIT"):
                for b in x:
                    m=re.match(r"([\d.]+) Hz, dot ([\d.]+) ms",b[2]);v.append((float(m[1])*float(m[2])/1e3,j["file"].split("/")[-1][:22],k.split("|")[1],b[1],b[2][:150]))
v.sort(reverse=True);print(len(v),"hits; median %.1f waves a dot; under 2: %d; under 4: %d; 4 or more: %d"%(v[len(v)//2][0],sum(q[0]<2 for q in v),sum(q[0]<4 for q in v),sum(q[0]>=4 for q in v)))
for q in v[:25]:print("%.1f"%q[0],*q[1:])
