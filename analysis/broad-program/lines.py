import sys,re
for f in sys.argv[1:]:
    P=[(float(a),float(b),int(c),int(d)) for a,b,c,d in re.findall(r"^\s*([\d.]+) s ([\d.]+) byte\s+(\d+) offset\s+(-?\d+)",open(f).read(),re.M)]; L=[]
    for t,r,b,o in P:
        for l in L:
            if t-l[1]<6 and abs(o-l[4])<150: l[1]=t; l[2]+=1; l[4]=o; l[5]=max(l[5],r); l[6].add(o); l[7]=b; break
        else: L.append([t,t,1,b,o,r,{o},b])
    L=[l for l in L if l[2]>=3]; print(f[-30:],len(P),"pieces over .8;",len(L),"lines,",sum(l[2] for l in L),"pieces,",round(sum(l[1]-l[0] for l in L)),"s"); 
    for l in L: print("  %.1f-%.1f s n %d bytes %d-%d offsets %d..%d best %.2f"%(l[0],l[1],l[2],l[3],l[7],min(l[6]),max(l[6]),l[5]))
