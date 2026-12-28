"""Puts 7a and the opening of 7b together. Run: python3 -I analysis/original-series/merge/merge.py > analysis/original-series/merge/merge.txt   (writes merged.tsv and opening.png)
Pairs: exactly the same colour, at most 40 places from the smooth path, each video used once, uncommon colours first, then the nearest. Unpaired videos go where the path puts them."""
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,H+"/../parts")
from overlap import *
from PIL import Image,ImageDraw,ImageFont
e=int(end); G=np.interp(np.arange(e),F,np.arange(270.)); ua=(np.arange(270)/269+F/F[-1])/2; ub=(np.arange(e)/(e-1)+G/269)/2
def pair(shift=0,W=40):
    y=xb[shift:shift+e]; q=sorted((all7[xa[i]]>12,abs(F[i]-j),i,j) for i in range(270) for j in range(e) if xa[i]==y[j] and abs(F[i]-j)<=W); s,t,o=set(),set(),[]
    for r,d,i,j in q:
        if i not in s and j not in t: s.add(i); t.add(j); o.append((i,j,r))
    return o
o=pair(); n=len(o); rare=sum(not r for *_,r in o); c=[len(pair(s)) for s in range(400,6800,100)]
print(f"7a {270} videos, opening of 7b {e}. Exact pairs {n}, of them {rare} in uncommon colours. The same against later stretches of 7b: middle {np.median(c):.0f}, most {max(c)}")
print(f"7a fills {270-n} pixels for 7b; 7b fills {e-n} for 7a; together {270+e-n} pixels")
ma={i:j for i,j,_ in o}; used={j for _,j,_ in o}; rows=[((ua[i]+ub[ma[i]])/2,xa[i],"both",i+1,ma[i]+1) if i in ma else (ua[i],xa[i],"7a",i+1,"") for i in range(270)]+[(ub[j],xb[j],"7b","",j+1) for j in range(e) if j not in used]; rows.sort(key=lambda r:r[0])
with open(H+"/merged.tsv","w") as f:
    f.write("place\tcolour\tin\tplace_in_7a\tplace_in_7b\n")
    for k,(u,x,w,i,j) in enumerate(rows): f.write(f"{k+1}\t{'%02x%02x%02x'%x}\t{w}\t{i}\t{j}\n")
f=ImageFont.load_default(18); wd=60; z=16; H3=[("7a",xa),(f"7b, its first {e}",xb[:e]),(f"Together: {len(rows)} pixels, more still missing",[r[1] for r in rows])]; im=Image.new("RGB",(wd*z+20,sum(34+z*-(-len(x)//wd) for _,x in H3)+10),"white"); d=ImageDraw.Draw(im); y=6
for nm,x in H3:
    d.text((10,y),nm+f". Read along each line, {wd} to a line",fill="black",font=f); y+=26
    for i,p in enumerate(x): d.rectangle((10+i%wd*z,y+i//wd*z,9+i%wd*z+z,y+i//wd*z+z-1),fill=tuple(p))
    y+=z*-(-len(x)//wd)+8
im.save(H+"/opening.png")
