import sys;sys.path.insert(0,'/tmp/work/hunt/pictures')
from lib import *
from PIL import Image
import csv
aud=[r['audio_md5'] for r in csv.DictReader(open(D+'../videos.csv'))]
def an(I,lab):
    x=dx[I];y=dy[I];b=(ci[I]-26);n=len(I);p=b.mean();print(lab,n,'ones',round(p,3))
    z=(b-p)/(p*(1-p))**.5
    for nm,k in (('row-major',y*50+x),('col-major',x*50+y)):
        o=np.argsort(k,kind='stable');v=z[o];print(nm,'r1..r8 z:',[round((v[L:]*v[:-L]).sum()/(n-L)**.5,1) for L in range(1,9)])
    # pair product vs displacement, analytic z = sum/sqrt(npairs)
    dxm=x[:,None]-x[None];dym=y[:,None]-y[None];Z=np.outer(z,z);iu=np.triu(np.ones((n,n),bool),1)
    r=np.hypot(dxm,dym)
    for a,c in((0,0),(.5,1.5),(1.5,3),(3,5),(5,8),(8,12),(12,20),(20,30)):
        m=iu&(r>=a)&(r<=c);print('  r%.1f-%.1f n=%d z=%.2f r=%.3f'%(a,c,m.sum(),Z[m].sum()/max(1,m.sum())**.5,Z[m].mean() if m.any() else 0),end=';')
    print()
    for nm,m in(('same row |dx|<=5',(dym==0)&(abs(dxm)<=5)),('same row far',(dym==0)&(abs(dxm)>5)),('same col |dy|<=5',(dxm==0)&(abs(dym)<=5)),('same col far',(dxm==0)&(abs(dym)>5))):
        m=m&iu;print('  ',nm,m.sum(),'z=%.2f'%(Z[m].sum()/m.sum()**.5))
    return x,y,b,z
f=lambda s:np.where((se==s)&dot&((ci==26)|(ci==27)))[0]
x,y,b,z=an(f(9),'S9')
for s in(6,10):an(f(s),f'S{s}')
i7=f(7);an(i7[i7<np.where(se==7)[0][0]+270],'S7a')
# Smoothed map
gx=np.arange(50);sg=2.
K=np.exp(-((gx[:,None]-x)**2)/(2*sg*sg));L=np.exp(-((gx[:,None]-y)**2)/(2*sg*sg))
num_=np.einsum('in,jn,n->ij',L,K,z);den=np.sqrt(np.einsum('in,jn->ij',L**2,K**2));M=num_/den
print('smoothed max/min z',M.max(),M.min(),'var (1 expected)',M.var())
im=np.full((50,50,3),90,np.uint8)
for X,Y_,B in zip(x,y,b):im[Y_,X]=[255]*3 if B else [0,0,0]
a=Image.fromarray(im).resize((600,600),0);g=Image.fromarray((M.clip(-4,4)*31+128).astype(np.uint8)).resize((600,600),0).convert('RGB')
o=Image.new('RGB',(1210,600));o.paste(a,(0,0));o.paste(g,(610,0));o.save(D+'s9_dotmap.png')
I=f(9);print('distinct cells',len(set(zip(x,y))),'dup-cell agreement',sum(b[i]==b[j] for i in range(len(x)) for j in range(i+1,len(x)) if x[i]==x[j] and y[i]==y[j]),'of',sum(1 for i in range(len(x)) for j in range(i+1,len(x)) if x[i]==x[j] and y[i]==y[j]))
