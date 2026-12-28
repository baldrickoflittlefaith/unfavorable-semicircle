"""speed_summary.py SPEED.tsv : best soundtracks for each piece, forwards and reversed."""
import sys,collections; D=collections.defaultdict(list); n=set()
for l in open(sys.argv[1]):
    k,c,tag,d,v,at,q,f=l.rstrip('\n').split('\t'); n.add(k); D[(tag,d)].append((float(v),f.split('/')[-1][:38],float(at),float(q)))
print(len(n),'soundtracks'); up=lambda t:t.split('@')[0]; A=collections.defaultdict(list)
for (tag,d),v in sorted(D.items()):
    g=up(tag); own='DELOCK-Nt' if 'DELOCK' in g else 'ROOT' if 'ROOT' in g else 'NEO' if g=='neo' else 'FORM'; w=sorted([x for x in v if own not in x[1]],reverse=True); A[(g,d)]+=[(*x,tag) for x in w]
    if d=='f': print(tag,'|','; '.join('%.3f %s at %.1f s x%.2f'%x for x in w[:3]))
for (g,d),v in sorted(A.items()): v.sort(reverse=True); print('ALL',g,'forwards' if d=='f' else 'reversed','best','; '.join('%.3f %s at %.1f s x%.2f (%s)'%x for x in v[:3]))
