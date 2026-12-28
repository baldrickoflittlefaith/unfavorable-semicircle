#!/usr/bin/env python3
"""Which printed characters look most like the handshake picture? python3 -I hs_glyphs.py CURVES.npz OUT.png FONT...
Every drawable character of the fonts (Latin capitals, digits, Greek, arrows, maths, technical, shapes, zodiac and other symbols) is stretched to the picture's box (ten rows, 48 columns), upright and upside down, with margins of 0-2 rows and 0-15 % at each side; score = correlation with the picture (square root of brightness, smoothed by one cell). A blind ranking, not a proof."""
import sys,numpy as np; from PIL import Image,ImageDraw,ImageFont
z=np.load(sys.argv[1]); T,A=z["T"],z["A"]; W=48; g=np.linspace(.035,.985,W); M=np.sqrt(np.clip(np.array([np.interp(g,T,a) for a in A])[::-1]/np.percentile(A,98),0,1)); H=len(M); M0=(M-M.mean())/M.std()
R=[(0x30,0x3a),(0x41,0x5b),(0x61,0x7b),(0x391,0x3c9),(0x2190,0x2200),(0x2200,0x2300),(0x2300,0x2400),(0x25a0,0x2600),(0x2600,0x2700),(0x2700,0x27c0)]; out=[]
for fn in sys.argv[3:]:
    ft=ImageFont.truetype(fn,120); miss=np.asarray(ft.getmask(chr(0xFFFFE))).tobytes() if ft.getmask(chr(0xFFFFE)).size[0] else b""
    for a,b in R:
        for u in range(a,b):
            m=ft.getmask(chr(u)); 
            if 0 in m.size or bytes(m)==miss or min(m.size)<8: continue
            G=Image.frombytes("L",m.size,bytes(m)); best=(-9,)
            for top in(0,1,2):
                for bot in(0,1,2):
                    for l in(0,3,7):
                        for r in(0,3,7):
                            C=np.zeros((H,W)); C[top:H-bot,l:W-r]=np.asarray(G.resize((W-l-r,H-top-bot),Image.BOX),float)/255; K=C.copy(); K[:,1:]+=.5*C[:,:-1]; K[:,:-1]+=.5*C[:,1:]
                            for fl,V in(("",K),(" upside down",K[::-1])):
                                if V.std()>0: c=float((M0*(V-V.mean())).mean()/V.std()); best=max(best,(c,fl,(top,bot,l,r)))
            out.append((best[0],chr(u),"U+%04X"%u,best[1],fn.rsplit("/",1)[1],best[2]))
out.sort(reverse=True); print(len(out),"characters, 162 placements each"); seen=[]
for o in out:
    if (o[1],o[3]) in seen: continue
    seen.append((o[1],o[3])); 
    if len(seen)<=20: print("%.3f %s %s%s %s"%o[:5])
for ch in"√♓♐VvZ7NMχ✓": 
    q=[(i,o) for i,o in enumerate(out) if o[1]==ch]; print(ch,"best rank %d of %d, score %.3f%s"%(q[0][0]+1,len(out),q[0][1][0],q[0][1][3]) if q else "absent")
print("median score %.3f, 99 %% %.3f"%(np.median([o[0] for o in out]),np.quantile([o[0] for o in out],.99)))
Image.fromarray((255*(1-M)).astype(np.uint8)).resize((W*16,H*32),0).save(sys.argv[2])
