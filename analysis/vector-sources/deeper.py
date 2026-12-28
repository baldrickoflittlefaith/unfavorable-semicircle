"""DUAL and FEND with the best 10,000 of the first pass refined in place of 300, and each of DUAL's four mirrored or turned forms counted.  PYTHON deeper.py WORK SO"""
from search import *
F=pickle.load(open(W+"/found.pkl","rb")); T=F["T"][:2]; ok=[date<b"2017-03",date<b"2016-05"]; R,_=first(T,ok,top=10000)
for l,g,(o,b,mi,sc,ph) in zip(("DUAL","FEND"),T,R):
    S=[];P=[]
    for i in range(0,len(o),500): s,p=refine(g,o[i:i+500],mi[i:i+500],sc[i:i+500],ph[i:i+500]); S.append(s);P.append(p)
    s=np.concatenate(S); k=np.argsort(-s)[:5]; print("%s: first pass of the 10,000 from %.3f to %.3f; refined: best five %s; their places in the first pass %s; best beyond place 300: %.3f; %s"%(l,b[0],b[-1],s[k].round(3).tolist(),(k+1).tolist(),s[300:].max(),"; ".join(name[o[i]][-50:] for i in k)))
import collections
print("\nallowed for DUAL (before March 2017) and for FEND (before May 2016), drawings and outlines, by set")
for s in SETS: k=np.array([n.startswith(s+"|") for n in name]); print("  %-16s all %6d %7d | DUAL %6d %7d | FEND %6d %7d"%(s,len(set(name[k])),k.sum(),*[x for o in ok for x in (len(set(name[k&o])),(k&o).sum())]))
late=[~ok[0],~ok[1]]; R,_=first(T,late,top=1000); print("beside it: the outlines left out for their date (Noto's emoji of May 2017, fonts and releases with later dates)")
for l,g,(o,b,mi,sc,ph) in zip(("DUAL","FEND"),T,R): s=np.concatenate([refine(g,o[i:i+500],mi[i:i+500],sc[i:i+500],ph[i:i+500])[0] for i in (0,500)]); k=np.argsort(-s)[:3]; print("  %s: %d outlines, best %s"%(l,late[l=="FEND"].sum(),"; ".join("%.3f %s %s"%(s[i],row(o[i])[2],name[o[i]][-50:]) for i in k)))
