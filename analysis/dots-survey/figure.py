"""python3 -B figure.py : dots.png from series.tsv. Only series whose frames are one plain colour"""
import csv,datetime as D,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as p
skip='OR DELOCK nameless PER REDLOC LONE WINGSET RETIO RESQEN SQEN CREM LOVE CRIMP RECOVER HULL UPRIGHT LANYARD BRING RATE +BELT +BROTHER BERING DIFF GEN LIMIT ROOT'.split()+['BRILL B','MAX_TEND MALFORM']
R=[r for r in csv.DictReader(open('series.tsv'),delimiter='\t') if r['series'] not in skip]
R.append(dict(date='2016-06-16',channel='twitter1',series='DEPTH',mean='9.8',low='9',high='10',dark_share='.5'))   # counted by extra.py on a joined copy
st={'one':('#111111','o','One black dot in every picture'),'ten':('#0072B2','o','Ten dots of mixed shades (faint ones not counted)'),'none':('#777777','X','No dots'),'few':('#D55E00','D','0 to 5 white dots, disputed accounts')}
f,a=p.subplots(figsize=(11,5.2),dpi=130); seen=set(); a.axvspan(D.date(2017,11,25),D.date(2020,2,1),color='#D55E00',alpha=.07,lw=0)
a.text(D.date(2018,12,31),12.35,'disputed Twitter account\nand third channel',ha='center',va='top',color='#A04000',fontsize=10)
for r in R:
    m=0 if r['series']=='NODE' else float(r['mean']); r.update(low=0,high=0) if r['series']=='NODE' else None   # NODE has only smudges
    k='none' if m<.05 else 'few' if r['channel'] in('twitter2','third') else 'one' if r['channel']=='first' and m<2 else 'ten'; c,mk,l=st[k]; d=D.date.fromisoformat(r['date'])
    a.plot([d,d],[float(r['low']),float(r['high'])],color=c,alpha=.3,lw=1.4,zorder=1); a.plot(d,m,mk,color=c,ms=6.5,mec='white',mew=.6,label=l if k not in seen else None,zorder=3 if k!='none' else 4); seen.add(k)
for t,d,y,dx,dy in (('Original series and LOCK',(2015,6,1),1,-50,10),('BRILL',(2016,2,14),float([r for r in R if r['series']=='BRILL'][0]['mean']),-34,6),('April 10 series, NIL',(2016,4,10),0,10,8),('POINT',(2017,1,29),0,-6,8),('NEO, AZO',(2018,5,1),0,-10,-14),('NODE',(2018,1,22),0,-14,-14)): a.annotate(t,(D.date(*d),y),xytext=(dx,dy),textcoords='offset points',fontsize=9,color='#333')
a.set_ylim(-1.2,12.6); a.set_yticks(range(0,13,2)); a.set_ylabel('Clear dots in one picture'); a.grid(axis='y',color='#ddd',lw=.6); a.set_axisbelow(True); [a.spines[x].set_visible(False) for x in('top','right')]
h,l=a.get_legend_handles_labels(); a.legend(h,l,loc='upper left',frameon=False,fontsize=9.5); a.set_xlim(D.date(2015,3,1),D.date(2020,2,1)); f.tight_layout(); f.savefig('dots.png')
