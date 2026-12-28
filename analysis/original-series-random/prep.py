# season n per line: letter(0-36 in EL's order, 99 none) title ; in posting order
import csv,sys,random
A="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ"
R=[r for r in csv.DictReader(open(sys.argv[1],encoding='utf-8')) if r['series']=='unnamed']
R.sort(key=lambda r:int(r['order']))
with open('real.txt','w') as f:
    for r in R:
        c=r['char']; c='*' if c.startswith('ABCDEF') else c
        f.write(f"{r['season']} {A.index(c) if len(c)==1 and c in A else 99} {r['number']}\n")
