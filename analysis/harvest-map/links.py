"""1c: shorter copies that tie one recording to another. python links.py map.tsv layers.json > links.txt     (layers.json from layers.py with 20 s)
A copy whose two ends lie in plays of different recordings (or at different places of the same one) by at least 4 s."""
import sys,json,numpy as np; from collections import defaultdict
r=np.loadtxt(sys.argv[1],skiprows=1); G=json.load(open(sys.argv[2]))[:4]; T=defaultdict(list)
def at(a,b): return [(chr(65+g),p+a-u,p+b-u) for g,pl in enumerate(G) for u,v,p in pl if min(b,v)-max(a,u)>=.6*(b-a)]
for s,e,cs,ce,D,L,sc,*_ in r:
    if 24200<s<24500: continue
    for g,a,b in at(s,e):
        for h,c,d in at(cs,ce):
            if g!=h or abs(a-c)>.1:
                if (g,a)<=(h,c): T[g,h,round(c-a)].append((a,b,c,d,sc,L,s,cs,c-a))
                else: T[h,g,round(a-c)].append((c,d,a,b,sc,L,cs,s,a-c))
for k,v in sorted(T.items(),key=lambda z:-sum(q[5] for q in z[1])):
    if sum(q[5] for q in v)<12: continue
    m=np.array(v); print("%s place + %.2f s = %s place: %d copies, together %.0f s, longest %.1f s, middle score %.2f; on %s from %.1f to %.1f"%(k[0],np.median(m[:,8]),k[1],len(v),m[:,5].sum(),m[:,5].max(),np.median(m[:,4]),k[0],m[:,0].min(),m[:,1].max()),"| e.g. HARVEST %.1f and %.1f"%(v[0][6],v[0][7]))
