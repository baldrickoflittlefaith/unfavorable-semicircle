"""Planted one-number-generator series, as plant_lcg.py, but on a given file (argv 7, e.g. real_best.txt).  Usage: plant_lcg_best.py GEN MAP STATE LOSS DRAWS SEASON FILE > file
MAP A: file = output % 37; MAP B: output scaled to 37.  The state is stepped before each output, as in C's rand()."""
import sys, random
gen,mp,state,loss,k,season=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
P={'msvc':(214013,2531011,2**32),'ansi':(1103515245,12345,2**32),'borland':(22695477,1,2**32),'delphi':(134775813,1,2**32),
   'minstd':(16807,0,2147483647),'minstd48271':(48271,0,2147483647),'vb6':(0x43FD43FD,0xC39EC3,2**24)}
a,c,m=P[gen]; s=state
def letter(s):
    if gen in('msvc','ansi','borland'): o=(s>>16)&0x7FFF; return o%37 if mp=='A' else o*37>>15
    if gen=='delphi': return (s>>16)%37 if mp=='A' else s*37>>32
    if gen.startswith('minstd'): return s%37 if mp=='A' else s*37//2147483647
    return s%37 if mp=='A' else (s*37)>>24
random.seed(state); R=[l.split() for l in open(sys.argv[7])]
for r in R:
    if r[0]!=season: continue
    while True:
        d=[]
        for _ in range(k): s=(a*s+c)%m; d.append(letter(s))
        if random.random()>=loss: break
    r[1]=str(d[0])
sys.stdout.writelines(' '.join(r)+'\n' for r in R)
