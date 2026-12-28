"""beside.py SEASON WIDTH SEED : the season (fold 2 hidden while placing) beside its scrambled copy of that seed, both by the new method, same scale"""
import sys; S,W,k=sys.argv[1],int(sys.argv[2]),sys.argv[3]; a=sys.argv[:]; sys.argv=[a[0],S,str(W)]
src=open('analysis/straighten2/pictures.py').read(); exec(src[:src.index("xf,_,nf=")])
L=[]
for f in ('true-order-1','pieces-'+k): z=np.load(f'{T2}/out/{S}-{W}-{f}.npz'); L.append((z['pos'].astype(int)-int(z['pos'][0]),z['x']))
m=max(q.max() for q,_ in L[:1])//W+1; L[1]=(L[1][0][L[1][0]<m*W],L[1][1][L[1][0]<m*W]); panels(L,0).save(f'{H_}-beside-scrambled.png')
