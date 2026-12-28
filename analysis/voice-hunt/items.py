"""items.py OUTDIR NOISE.pkl CATALOGUE.tsv...: one row per distinct soundtrack -> OUTDIR/items.tsv (id, rate, channels, seconds, copies, name, path); noise-clip pickle -> OUTDIR/noise/*.s16"""
import sys,os,pickle,re
import numpy as np
O=sys.argv[1]; os.makedirs(O+"/noise",exist_ok=True); s={}
for t in sys.argv[3:]:
    for l in open(t):
        m,c,sr,ch,d,p=l.rstrip("\n").split("\t")
        if c in("-",): continue
        s.setdefault(m,[int(sr),int(ch),float(d),0,p]); s[m][3]+=1
with open(O+"/items.tsv","w") as f:
    for k,v in pickle.load(open(sys.argv[2],"rb")).items():
        a=v["a"]; p=f"{O}/noise/{k[:8]}.s16"; np.clip(np.round(a*32768),-32768,32767).astype("<i2").tofile(p)
        f.write(f"{k[:8]}\t{v['sr']}\t{a.shape[1]}\t{len(a)/v['sr']:.1f}\t{v['count']}\tCLIP {v['label']} s{'-'.join(map(str,v['seasons'][:3]))} {v['ids'][0][1]}\t{p}\n")
    for m,(sr,ch,d,n,p) in sorted(s.items(),key=lambda z:z[1][2]):
        nm=os.path.basename(p).rsplit(".",1)[0].replace("\t"," "); f.write(f"{m[:8]}\t{sr}\t{ch}\t{d:.1f}\t{n}\t{nm}\t{p}\n")
