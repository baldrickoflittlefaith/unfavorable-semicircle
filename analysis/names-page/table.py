"""Prints the tables of word titles for the page names-and-numbers. Dates and counts come from the front matter of each page, "in a list" from the two word lists. python3 -B table.py > table.md"""
import re,glob
D='../hunt/kept/dictionary/'; H={l.split('/')[0].strip() for l in open(D+'hunspell/en_US.dic',encoding='utf-8',errors='replace')}|set(open(D+'cracklib/cracklib-small',encoding='utf-8',errors='replace').read().split())
FM={}
for f in glob.glob('../../wiki/pages/**/*.md',recursive=True):
    t=open(f,encoding='utf-8').read().split('\n---',1)[0]; FM[f.split('/')[-1][:-3]]=dict(re.findall(r'^(\w+): *"?(.*?)"?$',t,re.M))
M='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(); day=lambda d:f'{int(d[8:])} {M[int(d[5:7])-1]} {d[:4]}'
# title | page | account | link with the content | date if it differs from the page's first
A='''LOCK|lock|First|The voice spells the title from 0:27 (proven). The 2022 answers explain the name
OR_ and a number|or|First|The number is the length plus one second (proven). The word: none known
DELOCK|delock|First|None found. The voice says I AM NOT H. The answers call it "a counterpoint" to LOCK
PER|per|First|None known
BRILL B|brill-b|First|It looks like a BRILL video. The B is unexplained
BRILL|brill|First|The number is the place of the pixel (proven). The word: none known
QUOT|quot|First|None known. Its sound is the text "Estab Discon"
RELOCK|relock|Second|LOCK's picture again (proven)
EL|el|Twitter|None known
N* BRILL|n-brill|Second|The first 5,000 BRILL videos, joined (proven). "N*" is unexplained
RIA|ria|Twitter|None known
LEE|lee|Twitter|None known
REDLOC|redloc|Second|The voice spells REDLOCK, over DELOCK's music slowed down (proven)
CAB|cab|Twitter|None known. It is not the Windows archive format of that name
LONE|lone|Second|None known
ZUFCHO|zufcho|Second|None known. It is not Hebrew for "star"
MUL|mul|Twitter|None known
WINGSET|wingset|Second|None known
RETIO|retio|Second|None known
LIMIT|limit|Second|None known
NIL|nil|Twitter|None known
SQEN|sqen|Second|None in the video. CAB and MUL spell "sequence" in static five weeks before (link possible)
RESQEN|sqen|Second|It replaced SQEN and has the same sound, treated differently (proven)|2016-05-12
BRINE|brine|Second|None known
CREM|crem|Second|None known
FEND|fend|Second|None known. It holds the poem, as FOND does
LOVE|love|Second|None known
FOND|fond|Second|None known. It holds the poem, as FEND does
DEPTH|depth|Twitter|None known
JALVINSACH|jalvinsach|Second|None known
MAX_TEND, later MAX_TEND MALFORM|max-tend|Second|None known. The voice spells FREEBIRD3
⊕BROTHER|sn-brother|Newing|None known
BROTHER|brother|Second|None known. Its picture does not match that of ⊕BROTHER
RECOVER|recover|Second|None known. It shares 20 frames of flicker with CRIMP (proven)
HARVEST|harvest|Second|None known
SLIM|slim|Second|None known
RAPID|rapid|Second|None known
LOCUS|locus|Second|None known. "Set of points", its meaning in mathematics, would fit all 3D shapes
CRIMP|crimp|Second|None known. See RECOVER
CLEAN|clean|Second|None known
FOLD|fold|Second|None known
BREADTH|breadth|Second|None known
STEM|stem|Second|None known
LOYAL|loyal|OT|None known
UPRIGHT|upright|Second|None known. It shows DELOCK's grid
DIAGONAL|diagonal|Second|The answers say that the name belongs to MOTH
MOTH|moth|Second|The answers say that the name belongs to DIAGONAL. MOTH is a flat, slanting sheet (proven)
POINT|point|Twitter|None known
GOLDEN|golden|Second|None known
DUAL|dual|Second|None known
HULL|hull|Second|None known
BROAD|broad|Second|None known
LANYARD|lanyard|Second|None known
⊕RATE|rate|Newing|None known
⊕BELT|belt|Newing|The answers say that its picture began as "Saturn's belt" (not confirmed)
BRING|bring|Second|None known
CULLET|cullet|OT|None known. The answers give the original title as "Allen"
HOLDOUT|holdout|Second|None known
RESET_STRANGE_YD|reset-strange-yd|Second|Soon after it, the videos were deleted and the accounts then in use closed (proven)'''
B='''FMI|fmi|Twitter, second account
DDR_DONE|ddr-done|Twitter, second account
SECOND|second|Twitter, second account
STRAND|strand|Twitter, second account
REVI|revi|Twitter, second account
PORT|port|Third channel
RUN|run|Third channel
NODE|node|Third channel
SERN|sern|Third channel
ZORO|zoro|Third channel
COEF|coef|Third channel
NEO|neo|Third channel
AZO|azo|Third channel
DIFF|diff|Third channel
CFO|cfo|Third channel
GEN|gen|Third channel
ROOT|root|Third channel
FORM|form|Third channel'''
def inlist(t):
    w=[x for x in re.sub(r'and a number|MAX_TEND, later','',t).replace('N*','').replace(' B','').strip('⊕ _').lower().replace('_',' ').split()]
    g=[x in H for x in w]; return 'Yes' if all(g) else 'No' if not any(g) else 'In part'
def rows(S):
    for r in (l.split('|') for l in S.split('\n')):
        yield r,(r[4] if len(r)>4 else FM[r[1]]['date'])
a=list(rows(A)); assert [d for _,d in a]==sorted(d for _,d in a),[(r[0],d) for r,d in a]
print(f'TABLE A, {len(a)} titles\n\n| Title | First posted | Account | In a word list | Link between title and content |\n| --- | --- | --- | --- | --- |')
for r,d in a: print(f'| [[{r[1]}|{r[0]}]] | {day(d)} | {r[2]} | {inlist(r[0])} | {r[3]} |')
b=list(rows(B)); print(f'\nTABLE B, {len(b)} titles\n\n| Title | First posted | Account | In a word list |\n| --- | --- | --- | --- |')
for r,d in b: print(f'| [[{r[1]}|{r[0]}]] | {day(d)} | {r[2]} | {inlist(r[0])} |')
