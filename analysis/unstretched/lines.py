"""lines.py SPEED.tsv : for each restored sound and soundtrack, how many pieces share one speed and one line. Forwards and reversed."""
import sys,collections; D=collections.defaultdict(list)
for l in open(sys.argv[1]): k,c,tag,d,v,at,q,f=l.rstrip('\n').split('\t'); g,t=tag.split('@'); D[(g,d,k,c,f)].append((float(t),float(at),float(q),float(v)))
H=collections.defaultdict(collections.Counter); top=[]; files=set()
for (g,d,k,c,f),v in D.items():
    if ('form' in g and 'FORM' in f) or (g=='neo') or ('DELOCK' in g and 'DELOCK' in f) or ('ROOT' in g and 'ROOT' in f): continue
    files.add(k); n=0
    for a in v: w=[b for b in v if abs(b[2]/a[2]-1)<=.025 and abs((b[1]-a[1])-(b[0]-a[0])/a[2]*(1 if d=='f' else -1))<=1+.012*abs(b[0]-a[0])/a[2]]; n=max(n,len(w))
    H[(g,d)][n]+=1
    if n>=2: top.append((n,g,d,f.split('/')[-1][:45],sorted((round(b[0]),b[1],b[2],b[3]) for b in v)[:0]))
print(len(files),'soundtracks'); [print(g,'forwards' if d=='f' else 'reversed',': soundtracks by number of pieces in line',dict(sorted(h.items()))) for (g,d),h in sorted(H.items())]
for t in sorted(top,reverse=True)[:25]: print(t[:4])
