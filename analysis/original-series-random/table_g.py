"""Run G table: per output file, seeds searched, hits over the marks, and the highest screen counts against the 1e-7 chance level
and the marks of marks_deep.txt.  usage: table_g.py FILE... > table"""
import sys,re
print('file | seeds | draws | hits | best letters with one lost (mark 52) | best letters, no loss (15) | best titles (395) | best digits (19)')
for f in sys.argv[1:]:
    blocks=[];cur=None
    for l in open(f):
        m=re.match(r'# (raw|clock-step) seeds (\d+)\+(\d+), (\d+) draws, .*?, (\d+) over',l)
        if m: cur={'h':m.group(1),'n':int(m.group(3)),'d':m.group(4),'hits':int(m.group(5)),'L':[],'N':[],'T':[],'G':[]}; blocks.append(cur); continue
        m=re.match(r'#  (let s\d gap|let s\d|titles|dig s\d)\s+mean .* best (\d+)\s+1e-6: (\d+) 1e-7: (\d+)',l)
        if m and cur:
            k='L' if 'gap' in m.group(1) else 'N' if 'let' in m.group(1) else 'T' if 'titles' in m.group(1) else 'G'
            cur[k].append((int(m.group(2)),int(m.group(4))))
    for b in blocks:
        s=lambda k: '%d (1e-7 level %d)'%max(b[k]) if b[k] else '-'
        print(f"{f} | {b['h']} {b['n']:,} | {b['d']} | {b['hits']} | {s('L')} | {s('N')} | {s('T')} | {s('G')}")
