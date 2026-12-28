"""Checks of the page's figures: anagrams, exact titles on YouTube's own pages as saved by the Internet Archive, numbered titles, words in the two lists. python3 -B facts.py > facts.txt"""
import re,glob,html,csv,collections,json
R='../../'; f=lambda s:sorted(c for c in s.lower() if c.isalpha())
for a in ('initial bytes wrong','login is betray twin'): print('anagram of Stabilitory Newing:',a,f(a)==f('Stabilitory Newing'),len(f(a)),'letters')
for a,b in (('redloc','colder'),('neo','one')): print(a,'backwards' if a[::-1]==b else 'same letters' if f(a)==f(b) else 'no',b)
seen=collections.defaultdict(set)
for p in glob.glob(R+'sources/web-finds/youtube-wayback/*'):
    if '/20160530044942' in p: continue      # byte for byte the page of 12 June 2016, 08:21:24; it lists FOND 0 as six hours old
    s=re.sub(r'\\u([0-9a-fA-F]{4})',lambda m:chr(int(m[1],16)),html.unescape(open(p,encoding='utf-8',errors='replace').read()))
    for t in re.findall(r'title=\\?"([♐⊕][^"\\<]*)',s): seen[re.sub(r'\d+$','NUMBER',t.split('  - ')[0].strip())].add(p.split('/')[-1][:8])
print('\nTITLES ON SAVED YOUTUBE PAGES (first and last day seen)')
for k,v in sorted(seen.items(),key=lambda x:min(x[1])): print('  ',repr(k),min(v),max(v))
n=[int(r['number']) for r in csv.DictReader(open(R+'analysis/videos.csv',encoding='utf-8')) if r['series']=='unnamed']
c=collections.Counter(n); print('\nORIGINAL SERIES',len(n),'lowest',min(n),'highest',max(n),'pairs',sum(k*(k-1)//2 for k in c.values()),'expected',round(len(n)*(len(n)-1)/2/1e6),'digits',dict(collections.Counter(len(str(x)) for x in n)))
t=open(R+'sources/community-wiki/docs/April_10_twitter_series.md',encoding='utf-8').read(); print('10 APRIL, numbers in the community list',len(set(re.findall(r'♐(\d+)',t))))
brill=[int(r['number']) for r in csv.DictReader(open(R+'analysis/videos.csv',encoding='utf-8')) if r['series']=='brill']; print('BRILL held',len(brill),'highest',max(brill),'missing up to it',max(brill)+1-len(set(brill)),'(one more, 37067, survives as a copy)')
D='../hunt/kept/dictionary/'; H={l.split('/')[0].strip() for l in open(D+'hunspell/en_US.dic',encoding='utf-8',errors='replace')}; C=set(open(D+'cracklib/cracklib-small',encoding='utf-8',errors='replace').read().split())
print('\nWORDS: h in hunspell, c in cracklib')
for w in 'lock delock or per brill quot relock redloc el ria lee cab mul nil lone zufcho wingset retio limit sqen resqen brine crem fend love fond depth jalvinsach max tend malform brother recover harvest slim rapid locus crimp clean fold breadth stem loyal upright diagonal moth point golden dual hull broad lanyard rate belt bring cullet holdout reset strange yd port run node sern zoro coef neo azo diff cfo gen root form fmi ddr done second strand revi'.split(): print(' ',w,'h' if w in H else '-','c' if w in C else '-',end=';')
print()
