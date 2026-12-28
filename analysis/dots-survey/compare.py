"""python3 -B compare.py FRAMES.pkl > compare.txt : dots of accepted and disputed videos, on like backgrounds. See the end of CHECKS.txt"""
import sys,pickle,numpy as np,collections as C
src=open('measure.py').read().split('G=C.OrderedDict()')[0].replace("DATES=","DATES_=") ; exec(src)
AC={'first':('LOCK',),'second':'RELOCK|BRILL 49999|N_ BRILL|BRINE|numbered|FEND|FOND|MAX_TEND MALFORM|BROTHER|HARVEST|SLIM|RAPID|LOCUS|CLEAN|FOLD|BREADTH|STEM|MOTH|DIAGONAL|GOLDEN|DUAL|BROAD|JALVINSACH'.split('|'),'twitter1':('574016','EL','LEE','MUL','RIA','CAB'),'OT':('CULLET','LOYAL'),
    'twitter2':('FMI','DDR_DONE','SECOND (re-upload)','STRAND (re-upload)','REVI'),'third':('PORT','RUN','COEF','CFO','FORM','ROOT')}
B=((60,100),(100,130),(130,160),(160,201)); tot=C.defaultdict(lambda:np.zeros((4,2),int)); T0=[]
print(f"{'':32s} dark share of strong dots, by background | on dark frames: how many pictures, dots each (share of pictures with 0,1,2...), shade of the dots (10th, 50th, 90th percentile)")
for ch,names in AC.items():
    for s in names:
        tab=np.zeros((4,2),int); n0=[]; sh=[]
        for r in R:
            if r['channel']!=ch or r['series']!=s: continue
            for kind,t,F in r['parts']:
                if kind=='key' or not len(F): continue
                Y,b,d,m,col,flat=dots(F); st=m&(abs(d)>STR); last=None
                for k in range(len(F)):
                    now=(tuple(b[k].round()),tuple(np.flatnonzero(st[k])))
                    if now==last: continue
                    last=now; v=d[k][st[k]]
                    if Y[k]<60: n0.append(len(v)); sh+=list(v+Y[k])
                    for q,(lo,hi) in enumerate(B):
                        if lo<=Y[k]<hi: tab[q]+=[(v<0).sum(),len(v)]
        g='disputed' if ch in('twitter2','third') and s!='ROOT' else 'ROOT' if s=='ROOT' else 'LOCK' if s=='LOCK' else 'accepted'; tot[g]+=tab
        h=np.bincount(n0,minlength=6)/max(len(n0),1); sh=np.array(sh)
        print(f"{ch+' '+s:32s} "+' '.join(f'{a/n:4.2f}({n:4d})' if n>=20 else '   -      ' for a,n in tab)+f" | {len(n0):5d} "+(f"mean {np.mean(n0):5.2f}  "+' '.join(f'{x:.2f}' for x in h[:14])+(f"   shades {np.percentile(sh,[10,50,90]).round()}" if len(sh)>=20 else '') if len(n0)>=10 else ''))
        if len(n0)>=10: T0.append((g,s,np.mean(n0),max(n0)))
for g,t in tot.items(): print(f'{g:32s} '+' '.join(f'{a/n:4.2f}({n:4d})' if n>=20 else '   -      ' for a,n in t))
for g in ('accepted','disputed'): x=[a for q,_,a,_ in T0 if q==g]; print(g,'videos with dark frames',len(x),'mean dots each from',round(min(x),2),'to',round(max(x),2))
