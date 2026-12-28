"""The figure.   PY -B analysis/blind-subjects/figure.py WORK   (after build.py write; matplotlib)"""
import numpy as np,sys,csv
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
S,H=sys.argv[1],'analysis/blind-subjects/';J={r['id']:r for r in csv.DictReader(open(H+'judged.tsv'),delimiter='\t')}
show=[('hand','sharpened (lines)'),('windmill','sharpened (lines)'),('cat','few colours'),('moon','few colours'),('mushroom','very small'),('owl','very small'),('guitar','sparse dots'),('waves','every second row lost')]
true=dict(hand='hand',windmill='windmill',cat='cat',moon='Moon',mushroom='mushroom',owl='owl',guitar='guitar',waves='sea waves');col=dict(R='#5fd08a',N='#e0b050',W='#ff8f7a')
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':'#e8e8e8'});f,A=plt.subplots(2,4,figsize=(12,8.6),facecolor='#0c0c0c')
for a,(i,k) in zip(A.T.ravel(),show):
    m=np.clip(np.load(S+f'/made/{i}.npy'),0,255).astype(np.uint8);h,w=m.shape[:2]
    if i=='waves':m=np.repeat(m,2,0)
    a.set_facecolor('#0c0c0c');a.imshow(m,interpolation='nearest' if max(h,w)<120 else 'antialiased');a.set_xticks([]);a.set_yticks([]);[s.set_color('#444444') for s in a.spines.values()]
    a.set_title(f'{true[i]}\n',fontsize=12,color='#ffffff',fontweight='bold');a.text(.5,1.02,k,transform=a.transAxes,ha='center',va='bottom',fontsize=9.5,color='#aaaaaa')
    for v in '123':a.text(.5,-.04-.075*(int(v)-1),{'R':'right: ','N':'near: ','W':'wrong: '}[J[i]['v'+v]]+J[i]['name'+v],transform=a.transAxes,ha='center',va='top',fontsize=10,color=col[J[i]['v'+v]])
f.subplots_adjust(left=.02,right=.98,top=.92,bottom=.1,wspace=.06,hspace=.5);f.savefig(H+'known-pictures.png',dpi=110,facecolor='#0c0c0c')
