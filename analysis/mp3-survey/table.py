# The answers, by the rules in CHECKS.txt.   python3 -I table.py > table.txt     needs survey.tsv
import os,re,sys,collections,datetime,random,statistics
H=os.path.dirname(os.path.abspath(__file__))+'/'
inv={}
for l in open(H+'inventory.tsv'):
    r=l.rstrip('\n').split('\t')
    if len(r)==10 and r[9]: inv.setdefault(r[9],[]).append(r)
MARK={'vorbis':6.,'aac':10.3,'opus':7.1}
DATE={'NAMELESS':'2016-01-05','PER':'2016-02-02','OR':'2015-08-10','LONE':'2016-03-26','CRIMP':'2016-11-25','JALVINSACH':'2016-07-12','BROAD':'2017-03-30','LEE':'2016-03-18','LOYAL':'2016-12-24','CULLET':'2017-06-19','N BRILL':'2016-03-09','ZUFCHO':'2016-03-25',
'FEND':'2016-05-26','MAX TEND':'2016-07-14','RECOVER':'2016-09-23','LOCUS':'2016-11-16','RETIO':'2016-03-28','SQEN':'2016-05-03','RESQEN':'2016-05-03','CREM':'2016-05-24','LANYARD':'2017-05-12','RESET STRANGE YD':'2017-09-15','REDLOC':'2016-03-18','FOND':'2016-06-11','CLEAN':'2016-11-26',
'UPRIGHT':'2017-01-07','HULL':'2017-03-29','DIAGONAL':'2017-01-28','BRINE':'2016-05-16','BRING':'2017-06-02','HARVEST':'2016-10-10','LOVE':'2016-06-11','SLIM':'2016-10-11','BROTHER':'2016-09-23','FOLD':'2016-12-04','RELOCK':'2016-02-25','MOTH':'2017-01-29','RATE':'2017-05-17','574016':'2016-06-16',
'EL+RIA+LEE+10 April+NIL':'2016-03-07','EL':'2016-03-07','RAPID':'2016-11-11','GOLDEN':'2017-03-18','DUAL':'2017-03-19','BELT':'2017-05-17','SN BROTHER':'2016-09-03','DDR DONE':'2017-12-06','POINT':'2017-01-29','RIA':'2016-03-12','CAB+MUL':'2016-03-26','MUL':'2016-03-27','REVI':'2017-12-27','RUN':'2018-01-05','NIL':'2016-04-10',
'DEPTH':'2016-06-16','COEF':'2018-03-29','HOLDOUT':'2017-06-24','LOCK':'2015-07-18','AZO':'2018-05-03','ROOT':'2018-12-31','WINGSET':'2016-03-27','CFO':'2018-08-17','BRILL B':'2016-02-14','NEO':'2018-04-29','QUOT':'2016-02-21','DELOCK':'2015-12-28','LIMIT':'2016-03-29','FORM':'2019-12-31','NODE':'2018-01-22',
'DIFF':'2018-05-26','PORT':'2017-12-31','BRILL 49999':'2016-02-25','BRILL 50000s':'2016-02-25','GEN':'2018-10-14','STEM':'2016-12-07','BREADTH':'2016-12-05','BRILL':'2016-02-14','BERING':'?'}
def unit(r):
    g,f=r[0],r[1]; n=re.sub(r'\.\w+$','',f.split('/')[-1]); n=re.sub('[♐⊕]','',n).strip()
    if g.startswith('first-'):
        s=r[3].split(':')[0] if r[3] else 'BRILL'; return ('BRILL' if s=='BRILL' or 'BRILL' in n else 'season '+s),n
    d=f.split('/')[-2]
    if d=='April 10 Twitter series': return 'EL+RIA+LEE+10 April+NIL',n
    if d=='POINT series': return 'POINT',n
    if d in('CAB series','MUL series'): return 'CAB+MUL',n
    if n.startswith('-vYet'): return 'NAMELESS',n
    if n=='BERING-8MaRI8iq-iA': return 'BERING',n
    if g=='second' and re.match(r'BRILL 5',n): return 'BRILL 50000s',n
    if g=='second' and re.match(r'BRILL 49999',n): return 'BRILL 49999',n
    if g=='second' and re.match(r'\d{6}-',n): return 'BRINE',n
    if g=='sn' and 'BROTHER' in n: return 'SN BROTHER',n
    n2=re.sub(r'_',' ',n); 
    for k in sorted(DATE,key=len,reverse=True):
        if n2.upper().startswith(k): return k,n
    return {'N  BRILL':'N BRILL'}.get(n2[:8],'??'),n
out=[]
for l in open(H+'survey.tsv'):
    r=l.rstrip('\n').split('\t'); g,f,share,seas,codec,rate,ch,sec,loud,start,full,tre=r[:12]; z,p,zr,side=r[12:16]; z2,p2=r[16:18]; tries=r[20]; md5=r[21]
    I=inv[md5][0]; u,n=unit(I); sec,loud,tre=float(sec),float(loud),float(tre); chan={'first-clips':'first','first-other':'first'}.get(g,g)
    if u=='BERING': chan='disputed'
    d=DATE.get(u) or (datetime.datetime.fromtimestamp(int(I[3].split('from ')[1]),datetime.timezone.utc).strftime('%Y-%m-%d') if 'from' in I[3] else '?')
    kb=int(I[8] or 0)/1000 if I[8] not in('','None') else 0; differ=bool(re.search(r'\d[LR]\b',tries)); kb=kb/2 if differ else kb
    m=MARK[codec]; zz=float(z) if z!='-' else 0.; pl=int(p) if p!='-' else -1
    if zz>=m:
        near=p2!='-' and abs((int(p2)-pl+288)%576-288)<=1 and float(z2)>=m
        ans='yes' if near else 'yes, once only' ; why='' if near else ('too short for a second stretch' if z2=='-' else 'second stretch %s at %s'%(z2,p2))
    else:
        need={'vorbis':8,'opus':1}.get(codec) or (3 if kb>=120 else 8 if kb>=85 else 9e9)
        why='no sound' if loud<1 or z=='-' else 'format: AAC at %.0f kbit/s'%kb if need>1e9 else 'too short' if loud<need else 'too little treble (%.0f dB)'%tre if tre<-17 else 'AAC, between 6 and 10.3' if zz>=6 else ''
        ans="can't tell" if why else 'no'
    out.append(dict(chan=chan,unit=u,name=n,share=int(share),date=d,codec=codec,kb=kb,sec=sec,loud=loud,tre=tre,ans=ans,z=zz,pl=pl,rate=zr,side=side,z2=z2,p2=p2,why=why,tries=tries))
out.sort(key=lambda o:(o['date'],o['unit'],o['name']))
with open(H+'table.tsv','w') as F:
    print('channel\tname\tfile\tvideos\tdate\tcodec\tkbit_per_side\tseconds\tseconds_loud\ttreble_dB\tanswer\tz\tplace\trate\tside\tz_second\tplace_second\twhy',file=F)
    for o in out: print(*[o[k] if not isinstance(o[k],float) else round(o[k],1) for k in('chan','unit','name','share','date','codec','kb','sec','loud','tre','ans','z','pl','rate','side','z2','p2','why')],sep='\t',file=F)
c=collections.Counter(o['ans'] for o in out); print('Different soundtracks tested:',len(out),dict(c))
U=collections.OrderedDict()
for o in out: U.setdefault((o['chan'],o['unit'],o['date'] if not o['unit'].startswith('season') else ''),[]).append(o)
print('\nBY NAME\nchannel\tname\tdate\tsoundtracks\tyes\tyes once\tno\tcan\'t tell\tz of the yes\tplaces\treasons for can\'t tell')
units=[]
for (ch,u,_),v in U.items():
    y=[o for o in v if o['ans'].startswith('yes')]; k=collections.Counter(o['ans'] for o in v); no=k['no']; dec=len(y)+no; d=min(o['date'] for o in v)
    a=None if not dec else 'yes' if len(y)>=.9*dec else 'no' if no>=.9*dec else 'mixed'; pl=collections.Counter(o['pl'] for o in y)
    units.append((d,ch,u,a,pl))
    print(ch,u,d,len(v),k['yes'],k['yes, once only'],no,k["can't tell"],('%.1f-%.1f'%(min(o['z'] for o in y),max(o['z'] for o in y)) if y else '-'),' '.join(f'{a}:{b}' for a,b in pl.most_common(6)) or '-','; '.join(f'{b} {a}' for a,b in collections.Counter(re.sub(r' \(.*| at \d+.*','',o['why']) for o in v if o['ans']=="can't tell").most_common()),sep='\t')
D=[x for x in units if x[3] in('yes','no') and x[0]!='?']; Y=sum(x[3]=='yes' for x in D); print('\nGROUPING  units with an answer:',len(D),'yes',Y,'no',len(D)-Y,' mixed:',[x[2] for x in units if x[3]=='mixed'],' undated:',[x[2] for x in units if x[0]=='?'])
def tests(D,lab):
    if min(sum(lab),len(lab)-sum(lab))<5: print('  too few to say'); return
    ch=[x[1] for x in D]; o=sorted(range(len(D)),key=lambda i:D[i][0]); p=sum(lab)/len(lab)
    def chi(L): return sum((sum(L[i] for i in range(len(L)) if ch[i]==c)-ch.count(c)*p)**2/(ch.count(c)*p*(1-p)) for c in set(ch))
    cuts=[i for i in range(5,len(D)-4) if D[o[i]][0]!=D[o[i-1]][0]]
    def cut(L):
        s=[L[i] for i in o]; return max((abs(sum(s[:i])/i-sum(s[i:])/(len(s)-i)),i) for i in cuts)
    R=random.Random(1); a,(b,i)=chi(lab),cut(lab); na=nb=0
    for _ in range(10000): L=lab[:]; R.shuffle(L); na+=chi(L)>=a-1e-9; nb+=cut(L)[0]>=b-1e-9
    s=[lab[j] for j in o]
    print('  by channel: chi-square %.1f, p = %.4f'%(a,(na+1)/10001),{c:'%d of %d'%(sum(lab[j] for j in range(len(D)) if ch[j]==c),ch.count(c)) for c in sorted(set(ch))}); print('  by date: best cut before %s, share %.2f (%d) then %.2f (%d), p = %.4f'%(D[o[i]][0],sum(s[:i])/i,i,sum(s[i:])/(len(s)-i),len(s)-i,(nb+1)/10001))
print(' yes or no'); tests(D,[int(x[3]=='yes') for x in D])
D2=[x for x in D if x[3]=='yes']; print(' grid place of the yes units (most common):',[(x[0],x[2],x[4].most_common(1)[0][0]) for x in D2])
D3=[x for x in D2 if min(abs(x[4].most_common(1)[0][0]-q) for q in(1,48))<=1]; print(' place 48 against place 1:'); tests(D3,[int(abs(x[4].most_common(1)[0][0]-48)<=1) for x in D3])
print('\nNOT YES, z of 6 or more:'); [print('  ',o['chan'],o['name'],o['codec'],'z %.1f place %d'%(o['z'],o['pl']),o['why']) for o in out if o['z']>=6 and not o['ans'].startswith('yes')]
# The second, whole-file test, if it has been run
if os.path.exists(H+'whole.tsv'):
    M={'aac':9.5,'vorbis':6.6,'opus':6.6}; V=collections.OrderedDict(); A={o['name']:o for o in out}
    for l in open(H+'whole.tsv'):
        r=l.rstrip('\n').split('\t'); V.setdefault((r[3],r[0],r[1]),[]).append((float(r[5]),int(r[6]),'%s of %s'%(r[9],r[8]),r[4],r[2]))
    print('\nWHOLE-FILE TEST (added after the first answers). Marks',M,'\ndate\tchannel\tname\tsoundtracks\tpass\thighest z\tplace\tstretches that agree\tfirst test')
    for k,v in sorted(V.items()):
        for z,p,a,c,n in ([w for w in sorted(v,reverse=True) if w[0]>=M[w[3]]] or [max(v)]): print(*k,len(v),'YES '+n if z>=M[c] else 'none','%.1f'%z,p,a,A[n]['ans']+(' %.1f at %d'%(A[n]['z'],A[n]['pl'])),sep='\t')
