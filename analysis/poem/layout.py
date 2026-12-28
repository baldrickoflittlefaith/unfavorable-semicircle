"""How the poem lies on its page: each letter's place, compared with the one before.   python3 -I analysis/poem/layout.py
Input: letters.tsv. A step is DOWN (236 places on in the file) or RIGHT (1 place on). Letters covered by a multi-byte filler are left out."""
from collections import Counter
import random
R=[l.split("\t") for l in open("analysis/poem/letters.tsv").read().split("\n")[1:] if l.strip()]
q=[(int(r[1])*236+int(r[2]),r[5],int(r[3]),int(r[4])) for r in R]
words=[]; w=[]
for a in q:
    if a[1]=="<line end>": 
        if w: words.append(w); w=[]
        continue
    if w and (a[2]!=w[-1][2] or a[3]!=w[-1][3]+1): words.append(w); w=[]
    w.append(a)
if w: words.append(w)
used=[w for w in words if len(w)>1 and all(len(a[1])==1 and a[1]!="\ufffd" for a in w)]
pat=[]
for w in used:
    s="".join({1:"R",236:"D"}.get(b[0]-a[0],"?") for a,b in zip(w,w[1:])); pat.append(("".join(a[1] for a in w),s))
ok=[p for p in pat if "?" not in p[1]]
print("words with every letter clear:",len(ok),"of",len(words),"| other steps:",[p for p in pat if "?" in p[1]])
print("all down",sum("R" not in s for _,s in ok),"| all sideways",sum("D" not in s for _,s in ok),"| both",sum("R" in s and "D" in s for _,s in ok))
dr=[p for p in ok if "R" in p[1] and "D" in p[1] and "RD" not in p[1]]; rd=[p for p in ok if "RD" in p[1]]
print("down, then sideways to the end of the word:",len(dr),dr); print("sideways, then down again inside the word:",len(rd),rd)
# luck: put the same number of R steps anywhere in the same words
n=sum(s.count("R") for _,s in ok); L=[len(s) for _,s in ok]; T=sum(L); rng=random.Random(1); c=[]
for _ in range(10000):
    m=set(rng.sample(range(T),n)); i=0; k=0
    for l in L:
        s="".join("R" if i+j in m else "D" for j in range(l)); i+=l; k+="RD" in s
    c.append(k)
print("the same sideways steps placed anywhere: words that turn back down, fewest in 10,000 tries",min(c),"typical",sorted(c)[5000])
# across a space: what happens after a sideways ending
nxt=Counter()
for a,b in zip(words,words[1:]):
    if a[-1][2]==b[0][2] and len(a)>1 and b[0][3]==a[-1][3]+2:
        last={1:"sideways",236:"down"}.get(a[-1][0]-a[-2][0],"?"); nxt[(last,{472:"space down, letter down",237:"one down, one sideways",2:"both sideways"}.get(b[0][0]-a[-1][0],"other"))]+=1
print("word ended ... then over the space:",dict(nxt))
print("line ends in the poem, two characters each: side by side",sum(b[0]-a[0]==1 for a,b in zip(q,q[1:]) if a[1]==b[1]=="<line end>"),"one above the other",sum(b[0]-a[0]==236 for a,b in zip(q,q[1:]) if a[1]==b[1]=="<line end>"))
