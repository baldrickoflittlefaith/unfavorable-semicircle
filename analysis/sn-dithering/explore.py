"Added after grid.txt (descriptions): how BROTHER, RATE and BELT differ from random dots, distance by distance, and where."
from load import *
from family import *
def lag(m,o):
    dy,dx=o;h,w=m.shape;d=m-sm(m,4.);x=slice(max(0,-dx),w-max(0,dx));x2=slice(max(0,dx),w-max(0,-dx));return (d[:h-dy,x]*d[dy:,x2]).mean()/d.var()
O=[(0,1),(0,2),(0,3),(0,4),(1,0),(2,0),(3,0),(4,0),(5,0),(1,1),(1,-1),(2,1),(2,-1),(2,2),(2,-2)]
rng=np.random.default_rng(6)
if __name__=="__main__": print("%-34s"%"distance (down, across)"," ".join("%7s"%("%d,%d"%o) for o in O))
row=lambda n,m:print("%-34s"%n," ".join("%7.2f"%lag(m,o) for o in O))
for n,d in (S.items() if __name__=="__main__" else ()):
    r=d["red"];lo,hi=main2(r);m=(r<=(lo+hi)/2).astype(np.float32);h,w=m.shape;row(n,m)
    for t,q in (("top left",m[:h//2,:w//2]),("top right",m[:h//2,w//2:]),("bottom left",m[h//2:,:w//2]),("bottom right",m[h//2:,w//2:])): row("   "+t,q)
    e=sm(m,2.5);R=[[lag((rng.random(m.shape)<e).astype(np.float32),o) for o in O] for _ in range(200)]
    print("%-34s"%"   random dots, 200 made: lowest"," ".join("%7.2f"%v for v in np.min(R,0)));print("%-34s"%"   highest"," ".join("%7.2f"%v for v in np.max(R,0)))
    seen=set()
    for name,f,t,o in cands(r,(lo+hi)/2):
        if name in("Floyd-Steinberg","Atkinson","blue-noise mask","Bayer 4") and t.startswith("2.5, two main") and ("direction" not in t or t.endswith(" 0")): row("   made: "+name,o)
        if f=="sharpening" and t.startswith("2.5") and t.split(", ")[2] in("2 rounds","4 rounds"): row("   made: sharpening "+t[5:],o)
        if f=="plain": row("   made: plain",o)
