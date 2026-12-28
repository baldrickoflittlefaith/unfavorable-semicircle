#!/usr/bin/env python3
"""Compare detector scores across files. python3 -I report.py EVDIR [TOP]  -> per detector: median and spread of file maxima, top files with robust z"""
import sys,json,glob,numpy as np
top=int(sys.argv[2]) if len(sys.argv)>2 else 6; D=[json.load(open(f)) for f in glob.glob(sys.argv[1]+"/*.json")]; print(len(D),"files",round(sum(d["pos"] for d in D)/3600,1),"h, with sound",round(sum(d["active"] for d in D)/3600,1),"h")
nm=lambda f:f.rsplit("/",1)[1].split("-")[0][:22]
for k in ["dtmf","fsk_bell103o","fsk_bell103a","fsk_bell202","fsk_v21c1","fsk_v21c2","fsk_v23","fsk_rtty170","fsk_rtty850","two","sstv","morse"]:
    r=[]
    for d in D:
        b=max(((e[k][0],c) for c,e in d["ev"].items() if e.get(k)),default=None,key=lambda t:t[0][0]); r.append((b[0][0] if b else 0,nm(d["file"]),b[1] if b else "",b[0][1:] if b else ""))
    v=np.array([x[0] for x in r]); md=np.median(v); mad=1.48*np.median(abs(v-md))+.01; r.sort(key=lambda t:-t[0]); print("\n%s  median %.2f  90%% %.2f"%(k,md,np.quantile(v,.9))); [print("   %.2f z%.1f %s %s %s"%(x[0],(x[0]-md)/mad,*x[1:])) for x in r[:top]]
print("\nDTMF runs over .75:",sorted([(sum(e.get("dtmf_n",0) for e in d["ev"].values()),nm(d["file"])) for d in D],reverse=True)[:8])
print("\nsteady tones"); STD={"CNG/cal 1100":1100,"V25 1300":1300,"CED 2100":2100,"Bell ans 2225":2225,"1270":1270,"1070":1070,"980":980,"1180":1180,"1650":1650,"1850":1850,"VIS 1900":1900,"SSTV 1200":1200,"dial 350":350,"dial/ring 440":440,"425":425,"480":480,"620":620,"SIT 950":950,"SIT 1400":1400,"SIT 1800":1800}
for d in sorted(D,key=lambda d:nm(d["file"])):
    t=sorted({(round(x[0],1),x[1],x[2]) for e in d["ev"].values() for x in e.get("tone",[])},reverse=True)
    if t: print("  ",nm(d["file"]),max(e.get("tone_n",0) for e in d["ev"].values()),"runs; longest",t[:4],"near standard:",[(n,a,b) for a,b,f in t for n,g in STD.items() if abs(f-g)<=8 and f>=300][:4])
