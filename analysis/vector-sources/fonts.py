"""Outlines of font characters, as library.py writes them.  PYTHON -I fonts.py WORK SO NAME FILE-LIST     fonts with more than 8,000 characters are left out"""
import sys, os; W,so,n,lst=sys.argv[1:5]; os.environ["OUTLINE_SO"]=so; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from svg import *; from fontTools.ttLib import TTFont, TTCollection; from fontTools.pens.svgPathPen import SVGPathPen; import logging; logging.disable(50); N=128
seen=set(); R=open(f"{W}/lib/{n}.ring","wb"); G=open(f"{W}/lib/{n}.mask","wb"); T=open(f"{W}/lib/{n}.tsv","w"); c=dict(fonts=0,skipped=0,characters=0,outlines=0,same=0); E=np.diag([1.,-1.,1.])
for f in open(lst).read().split("\n"):
    if not f: continue
    try: t=TTFont(f,fontNumber=0,lazy=True); gs=t.getGlyphSet(); names=t.getGlyphOrder(); y=int(t["head"].modified/31556952+1904)
    except Exception: c["skipped"]+=1; continue
    if len(names)>8000: c["skipped"]+=1; continue
    c["fonts"]+=1
    for g in names:
        try: p=SVGPathPen(gs); gs[g].draw(p); q,s=flat(p.getCommands(),E)
        except Exception: continue
        if len(q)<3 or not len(s): continue
        c["characters"]+=1; P=[(q,s,False,True,g)]; m=mask(P,N,bbox(P))[0]; o,A,x,yy=rings(m)
        if A<40: continue
        k=np.packbits(o).tobytes()
        if k in seen: c["same"]+=1; continue
        seen.add(k); R.write(k); G.write(np.packbits(m).tobytes()); T.write("\t".join([n,os.path.basename(f)+"/"+g,str(y),"whole","-1","%d"%A])+"\n"); c["outlines"]+=1
print(n,c,flush=True)
