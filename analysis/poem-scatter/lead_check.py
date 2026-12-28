"""Second check of the rule of 235, written apart from steps.py.   python3 -B analysis/poem-scatter/lead_check.py > analysis/poem-scatter/lead_check.txt
Only the places of the path are taken from table.tsv. 1: is 235 the only block length that explains all steps? 2: do the spaces it gives agree with those HOLDOUT spells out as a noise of their own?
Marks, written first: 1: no other length from 150 to 400 leaves only remainders 1 and 2. 2: every space of HOLDOUT is given and no other, apart from the places where the wording differs."""
import csv,re
R=[r for r in csv.DictReader(open('analysis/poem-scatter/table.tsv',encoding='utf-8'),delimiter='\t') if r["number on the poem's path"]!='']
R.sort(key=lambda r:int(r["number on the poem's path"])); p=[int(r['place']) for r in R]; c=[r['reading'] for r in R]; d=[b-a for a,b in zip(p,p[1:])]
print(len(p),'characters,',len(d),'steps')
f=sorted(((sum(x%n in(1,2) for x in d)/len(d),n) for n in range(150,401)),reverse=True); print('share of steps with remainder 1 or 2, best block lengths:',[(n,round(s,3)) for s,n in f[:5]])
odd=[x for x in d if x not in(1,2,236,237,472)]; print('steps other than 1, 2, 236, 237 and 472:',odd,'remainders after 235:',[x%235 for x in odd],'| chance for all: %.0e'%((2/235)**len(odd)))
t=c[0]
for x,k in zip(d,c[1:]): t+=(' ' if x%235==2 else '')+k
t=t.replace('<CR>','\r').replace('<LF>','\n'); t=re.sub(r'sym:[\d.]+','?',t)
lines=[l for l in t.replace('\r','').split('\n')]
H="""By the swing of the square man|the tide of the seawater|seeps beneath the hidden rock|In the murkiness a generation will soon arrive|Violet orange often|gives rise to the the blue moon of yesteryear|A day in a drop is an ocean in a monsoon|To generate clouds a storm becomes frightened|A synchronized system is well distilled|While truth is carefully allocated|Such is a message of a simple thing|A source of lost ancient wishes|The time of tommorow is the bed of tracks|Hidden best of all is the distortion in flesh|The aggregate is abrasive the bureaucracy belated|A time for new ages comes at a cost and wind of silence|For the lost past is a answer to hope|The future has penmanship |Ink of its work has already been split""".split('|')  # wording and spaces as HOLDOUT spells them (wiki page on HOLDOUT); its lines run together, with a space only after "penmanship"
g=0
for i,(a,h) in enumerate(zip(lines,H),1):
    w=lambda s:[len(re.sub('[,.]','',x)) for x in s.split(' ')]
    same=w(a)==w(h); g+=same
    if not same or a.endswith(' '): print('line',i,repr(a),'| HOLDOUT',repr(h),'| word lengths and spaces agree:',same)
print('lines whose spaces agree:',g,'of',len(H))
