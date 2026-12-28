exec(open('h2.py').read().split('v=px')[0])
v=px(x,P)
b=[]
for w in np.arange(219.5,222,0.05):
    # row-to-row corr with fractional width over long lag 10 rows
    k=np.arange(20000,60000);
    b.append((np.corrcoef(v[k],np.interp(k+w,np.arange(len(v)),v))[0,1],np.corrcoef(v[k],np.interp(k+4*w,np.arange(len(v)),v))[0,1],round(w,2)))
print(sorted(b,reverse=True)[:3],sorted(b,key=lambda t:-t[1])[:3])
w=sorted(b,key=lambda t:-t[1])[0][2]
def fr(v,w,rows,st=0,ph=0,sc=2):
    R=rows;idx=(st+np.arange(R)[:,None]*w+np.arange(int(w))+ph).round().astype(int);im=v[idx]
    lo,hi=np.percentile(im,[1,98]);im=(np.clip((im-lo)/(hi-lo),0,1)*255).astype('u1')
    p=Image.fromarray(im);return p.resize((p.width*sc,p.height*sc),0)
for nm,vv in(('mean',v),('rms',px(x,P,'rms'))):
    fr(vv,w,420,sc=2).save('h3_%s.png'%nm)
