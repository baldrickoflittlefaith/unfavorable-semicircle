import sys;sys.path.insert(0,'/tmp/work/hunt/pictures')
from lib import *
from PIL import Image
I=np.where(se==99)[0];off=I[0]
FR=np.zeros((len(I),3750),np.uint8)
for p in range(3):
    a=np.load(D+f'yuv{p}.npy',mmap_mode='r');k=np.arange(p,len(se),3);m=k>=off;FR[k[m]-off]=a[m]
Y=FR[:,:2500].astype(int);bg=np.median(Y,1).astype(int);dv=Y-bg[:,None];c=ci[I];N=num[I]
pk=dv>12
n=pk.sum(1);print('specks>12 brighter: pct',np.percentile(n,[0,5,25,50,75,95,100]),'darker<-12',np.percentile((dv<-12).sum(1),[5,50,95]))
print('noise sd pct',np.percentile(dv.std(1),[1,50,99]))
print('speck height distribution',np.percentile(dv[pk],[5,25,50,75,95]))
# position uniformity
q=pk.sum(0);e=q.mean();print('cell counts mean %.1f var %.1f (Poisson 1)'%(e,q.var()/e),'p',chi2sf(((q-e)**2/e).sum(),2499))
rows=pk.reshape(-1,50,50).sum((0,2));cols=pk.reshape(-1,50,50).sum((0,1));
for nm,v in(('row',rows),('col',cols)):print(nm,'chi2 p %.1e'%chi2sf(((v-v.mean())**2/v.mean()).sum(),49),'even/odd',v[::2].sum(),v[1::2].sum(),'edge',v[:3],v[-3:])
# persist between videos?
g=c>=0
o=(pk[:-1]&pk[1:]).sum();ex=(n[:-1]*n[1:]).sum()/2500;print('overlap consecutive',o,'exp %.0f'%ex)
print('char~count KW p',kw(c[g],n[g])[2],'char~max pos x/y',kw(c[g],dv[g].argmax(1)%50)[2],kw(c[g],dv[g].argmax(1)//50)[2],'count parity',cont(c[g],n[g]%2)[2],'count mod36',cont(c[g],n[g]%36)[2])
f=T['rgb'][I]
print('char~colour',[ '%.2g'%kw(c[g],f[g,k])[2] for k in range(3)])
# char-conditional mean speck map: per char per cell chi2
O=np.stack([pk[c==k].sum(0) for k in range(36)]);E=O.sum(1)[:,None]*O.sum(0)[None]/O.sum();x=((O-E)**2/E).sum();print('char x cell p',chi2sf(x,35*2499))
im=Image.fromarray((np.clip(np.stack([Y[c==k].mean(0)-bg[c==k].mean() for k in range(36)])*20+100,0,255)).astype(np.uint8).reshape(36,50,50)[:, :].transpose(1,0,2).reshape(50,1800))
im.resize((1800,50)).save(D+'brill_charmean.png')
A_=np.zeros((29274,3));A_[N]=f
Image.fromarray(np.vstack([A_,np.zeros((726,3))]).reshape(30,1000,3).astype(np.uint8)).resize((1500,360),0).save(D+'brill_1000.png')
j=np.linspace(0,len(I)-1,21).astype(int);np.save(D+'brill_n.npy',n)
s=Image.new('L',(7*206,3*206))
for a,b in enumerate(j):s.paste(Image.fromarray(np.clip((dv[b]*5+100),0,255).astype(np.uint8).reshape(50,50)).resize((200,200),0),(a%7*206,a//7*206))
s.save(D+'brill_frames.png')
