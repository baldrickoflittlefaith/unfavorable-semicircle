"""rule2.py SEASON : reads season-S-draw.txt and season-S-scrambled.txt and applies rule 2 (CHECKS.txt). The candidate with the better hidden score, for the season and for each copy alike."""
import re,sys
S=sys.argv[1]; H='analysis/straighten/season-'+S; t=open(H+'-draw.txt').read(); w=re.search(r', (\d+) wide',t)[1]
new,old,post=map(float,re.search(r'whole: rule \S+, new (\S+), old (\S+), as posted \(best order\) (\S+)',t).groups()); lost=[int(v) for v in re.search(r'new program (\d+), old program (\d+)',t).groups()]
use='old' if old>=new else 'new'; print(f'season {S}, {w} wide. Rule 2 draws it by the {use} program: hidden, five folds: new {new:.3f}, old {old:.3f}, as posted {post:.3f}; lost by it {lost[use=="old"]}')
R=[(m[0],float(m[1]),float(m[2])) for m in re.findall(r'^  ([a-z ]+) \d+: \S+ \| \S+; (\S+); (\S+) \|',open(H+'-scrambled.txt').read(),re.M)]
c={k:[max(a,b) for q,a,b in R if q==k] for k in ('true order','shuffled','pieces')}; T=c['true order'][0]; P=c['pieces']; Q=c['shuffled']; lead=T-max(P)
print(f'one hidden fifth, same choice for all: true order {T:.3f}; pieces {" ".join("%.3f"%v for v in P)}; shuffled {" ".join("%.3f"%v for v in Q)}'); print(f'above every copy: {T>max(P+Q)}; lead over the best pieces {lead:.3f} (0.10 asked): {"PASSED" if T>max(P+Q) and lead>=.1 else "FAILED"}; the pieces alone give {sum(P)/len(P)/T:.0%} of the score')
