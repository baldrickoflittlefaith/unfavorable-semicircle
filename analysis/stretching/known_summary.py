import sys,collections
n=collections.defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f):
        a=l.rstrip('\n').split('\t'); r=a[-1].split('|| ')[1].split(' ')[0]; n[(f.split('/')[-1],a[1])].append((r==a[0],r,a[2],a[3]))
for k,v in n.items(): print(k[0],k[1],f'{sum(q[0] for q in v)} of {len(v)} right; wrong or not named:',' '.join(f'{s}x{x}={r}' for o,r,s,x in v if not o))
