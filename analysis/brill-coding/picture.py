"""PY -B picture.py TMP > picture.txt : step 5 and the first yardstick of step 6. Draws picture.png: rows 1 to 30 of the BRILL picture, natural, and with colour strengthened four times"""
import sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
T=sys.argv[1]+'/'; m=np.concatenate([np.load(T+f'b{k}.npz')['m'] for k in (0,1)]).astype(np.float32)/100; i=np.concatenate([np.load(T+f'b{k}.npz')['i'] for k in (0,1)]); num=np.array([int(l.split('\t')[0]) for l in open(T+'brill.tsv').read().split('\n') if l])[i]
B=np.full((30000,3),np.nan); B[num]=np.stack([np.median(m[:,:2500],1),np.median(m[:,2500:3125],1),np.median(m[:,3125:],1)],1)
def rgb(q): y,u,v=(q[...,0]-16)*255/219,(q[...,1]-128)*255/224,(q[...,2]-128)*255/224; return np.stack([y+1.402*v,y-.344136*u-.714136*v,y+1.772*u],-1)
P=np.asarray(Image.open('../../sources/community-wiki/docs/june_22_brill_composite.jpg').convert('RGB'))[:30].reshape(-1,3).astype(float); r,g,b=P.T
Q=np.stack([16+219/255*(.299*r+.587*g+.114*b),128+224/255*(-.168736*r-.331264*g+.5*b),128+224/255*(.5*r-.418688*g-.081312*b)],1)
ok=~np.isnan(B[:,0]); n=np.arange(30000); print('videos against the picture posted in 2022: agreement (1 = same), and error left after one straight-line fit, middle / 90%, in levels')
for t,q in (('up to 21001',ok&(n<21002)),('from 21002',ok&(n>21001)),('10000 to 18237',ok&(n>=10000)&(n<18238))):
    o=[]
    for c in range(3):
        k=np.polyfit(Q[q,c],B[q,c],1); e=np.abs(B[q,c]-np.polyval(k,Q[q,c])); o.append('%s %.3f, %.2f / %.2f, slope %.2f'%('YUV'[c],np.corrcoef(Q[q,c],B[q,c])[0,1],np.median(e),np.quantile(e,.9),k[0]))
    print(t,q.sum(),*o,sep=' | ')
print('agreement by row, U and V:',' '.join('%d:%.2f/%.2f'%(w+1,*[np.corrcoef(Q[q,c],B[q,c])[0,1] for c in (1,2)]) for w in range(30) for q in [ok&(n//1000==w)] if q.sum()>50))
for t,q in (('up to 21001',ok&(n<21002)),('from 21002',ok&(n>21001))): print(t,'different background colours (U and V, whole levels):',len(np.unique(np.rint(B[q,1:]),axis=0)),'spread of U and V: %.2f %.2f'%tuple(B[q,1:].std(0)),'in the 2022 picture: %.2f %.2f'%tuple(Q[q,1:].std(0)),'share within 1 level of grey: %.1f%%'%(100*(np.abs(B[q,1:]-128).max(1)<=1).mean()))
S=lambda q:np.clip(rgb(np.stack([q[:,0],128+4*(q[:,1]-128),128+4*(q[:,2]-128)],1)),0,255)
def im(x): x=np.nan_to_num(x.clip(0,255))/255; return x.reshape(30,1000,3)
BG,INK,ORANGE='#0c0c0c','#f3f3f1','#e76624'; plt.rcParams.update({'font.family':'Noto Sans','font.size':20,'figure.facecolor':BG,'savefig.facecolor':BG,'text.color':INK})
fig=plt.figure(figsize=(14,15))
for y,x,t in ((.675,rgb(B),'Saved videos, colors as they are'),(.345,S(B),'Saved videos, color made four times stronger'),(.015,S(Q),'The picture posted in 2022, color made four times stronger')):
    a=fig.add_axes([.01,y,.98,.285]); a.imshow(im(x),interpolation='nearest',aspect='auto'); a.axis('off'); a.set_title(t,loc='left',pad=7); a.plot([-.5,1.5,1.5,999.5],[21.5,21.5,20.5,20.5],color=ORANGE,lw=2)
fig.savefig('picture.png',dpi=100)
