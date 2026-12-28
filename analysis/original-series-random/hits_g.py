"""Run G, second stage: collect the letter HIT lines of the run-G outputs as 'ORDER seed step window' (one per seed, step, window,
order); other HIT kinds go to stderr.  usage: hits_g.py FILE... > hits_g.txt"""
import sys
EL='0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ'; seen=set()
for f in sys.argv[1:]:
    order=EL
    for l in open(f):
        if l.startswith('== order'): order=l.split()[2]
        if not l.startswith('HIT'): continue
        w=l.split()
        if w[0:2]==['HIT','seed'] and w[3]=='let':
            key=(order,w[2],w[4][1:],w[-1])
            if key not in seen: seen.add(key); print(*key)
        else: sys.stderr.write(f+': '+l)
