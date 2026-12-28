"""pictures.py SEASON WIDTH [PRESENTCSV] : from the saved layout. Panels: as posted, present method, new method; same scale, same cut. Whole pixels of real colours only; the averaged version is a file of its own. No words inside."""
from cases import *; import st
S,W=sys.argv[1],int(sys.argv[2]); K=6 if W>=60 else 10; H_='analysis/straighten2/season-'+S; z=np.load(f'{T2}/out/{S}-{W}.npz'); x,pos,sam,cer=z['x'],z['pos'].astype(int),z['samples'].astype(int),z['cer']; vid=[str(v) for v in z['vid']]; n=len(x)
Q=np.array([(a+b,a,a+c) for a in range(40,120,4) for b in (-12,-6,0,6,12) for c in (-12,-6,0,6,12)],float); far=[min(np.sqrt(((x-q)**2).sum(1)).min(),np.sqrt((255-x-q)**2).sum(1).min() if 0 else np.sqrt(((255-x-q)**2).sum(1)).min()) for q in Q]; EMPTY=Q[int(np.argmax(far))]; OUT=np.array((18,18,20.))
print(f'season {S}: empty places are drawn in {EMPTY.astype(int).tolist()}, the nearest colour of the season or its inverse is {max(far):.0f} levels away')
def grid(q,y,inv,rows):
    A=np.empty((rows*W,3)); A[:]=OUT; A[q.min():q.max()+1]=EMPTY; A[q]=255-y if inv else y; return A.reshape(rows,W,3)
def big(A): return np.clip(A,0,255).round().astype(np.uint8).repeat(K,0).repeat(K,1)
def panels(L,inv):
    rows=max(q.max() for q,_ in L)//W+1; P=[big(grid(q,y,inv,rows)) for q,y in L]; g=np.zeros((len(P[0]),3*K,3),np.uint8); g[:]=OUT; o=[P[0]]
    for p in P[1:]: o+=[g,p]
    o=np.hstack(o); f=np.empty((len(o)+4*K,o.shape[1]+4*K,3),np.uint8); f[:]=OUT; f[2*K:-2*K,2*K:-2*K]=o; return Image.fromarray(f)
xf,_,nf=st.season(S,'file'); L=[(np.arange(n),xf)]; new=pos-pos[0]
if len(sys.argv)>3:
    R=list(csv.DictReader(open(sys.argv[3]))); q={r['youtube_id']:int(r['row'])*W+int(r['column']) for r in R}; old=np.array([q[v] for v in vid]); d=np.exp(2j*np.pi*((old-new)%W)/W).mean(); c=int(round(np.angle(d)*W/(2*np.pi)))%W; new=new+c      # the new picture is cut where it agrees best, in the middle, with the present one
    L[0]=(np.arange(n)+old.min()%W,xf); L.append((old-old.min()//W*W,x)); print(f'cut taken from the present picture: first video of the new one in column {c}, of the present one in {old.min()%W}; videos in the same column within 1, whole picture: {(abs((old-new+W//2)%W-W//2)<=1).mean():.0%}, pairs of the present picture kept: {score(new,old,W)[3]:.0%}')
L.append((new,x))
for inv,nm in ((0,''),(1,'-inverted')): panels(L,inv).save(f'{H_}-three{nm}.png'); panels(L[-1:],inv).save(f'{H_}-new{nm}.png')
# averaged: every drawn layout, shifted row by row onto the main one by its middle offset over the row and the three on each side
rows=new.max()//W+3; A=np.zeros((rows*W,3)); N=np.zeros(rows*W)
for s in sam:
    s=s-s[0]+new[0]; d=s-new; r=new//W; m=np.array([np.median(d[(r>=k-3)&(r<=k+3)]) for k in range(r.max()+1)]).round().astype(int); q=s-m[r]; ok=(q>=0)&(q<rows*W); np.add.at(A,q[ok],x[ok]); np.add.at(N,q[ok],1)
v=N>=max(2,.1*len(sam)); G=np.empty((rows*W,3)); G[:]=EMPTY; G[v]=A[v]/N[v][:,None]; G[:new.min()]=OUT; G[new.max()+1:]=OUT; G=G.reshape(rows,W,3)[:new.max()//W+1]
for inv,nm in ((0,''),(1,'-inverted')):
    B=G.copy(); k=v.reshape(rows,W)[:len(B)]; k=k&(np.arange(k.size).reshape(k.shape)>=new.min())&(np.arange(k.size).reshape(k.shape)<=new.max())
    if inv: B[k]=255-B[k]
    f=np.empty((len(B)*K+4*K,W*K+4*K,3),np.uint8); f[:]=OUT; f[2*K:-2*K,2*K:-2*K]=big(B); Image.fromarray(f).save(f'{H_}-averaged{nm}.png')
row,col=new//W,new%W
with open(H_+'.csv','w') as f_:
    f_.write('season,position,colour,row,column,title_number,youtube_id,expected_right\n')
    for k in range(n): f_.write(f'{S},{new[k]},{"".join("%02x"%int(u) for u in x[k])},{row[k]},{col[k]},{z["num"][k]},{vid[k]},{"" if np.isnan(cer[k]) else "%.2f"%cer[k]}\n')
rw=[np.nanmean(cer[row==k]) if (~np.isnan(cer[row==k])).any() else np.nan for k in range(row.max()+1)]; print('expected share of right pairs by row:',' '.join('-' if np.isnan(v) else '%.2f'%v for v in rw))
