"""Damages the known pictures as the composites are, checks the level, and writes the viewers' folders.
nice PY -B analysis/blind-subjects/build.py WORK level|write     (project folder; numpy, scipy, Pillow)
WORK/raw holds the pictures of fetch.py, chosen.tsv says which file is used. Key: key.tsv."""
import numpy as np,csv,sys,os,colorsys
from PIL import Image
from scipy.ndimage import gaussian_filter as G, correlate
H='analysis/blind-subjects/';S=sys.argv[1]+'/';rows=lambda n:list(csv.DictReader(open(H+n),delimiter='\t'))
Z=np.load('analysis/shared-sources/set.npz')
KIND={'sharpened':['LOCK','RELOCK','BROTHER','PORT','GOLDEN top left, first','HARVEST top left, first','HARVEST top left, second','HARVEST bottom','RUN','BRILL'],
 'sparse dots':['GOLDEN top right, first','GOLDEN bottom left, first','GOLDEN bottom right, first','HARVEST top right','JALVINSACH even rows','JALVINSACH odd rows','STRAND'],
 'few colours':['CLEAN','NODE','CFO','GEN','Season 16','SN BROTHER','SN RATE'],'very small':['FMI','COEF','Season 17','REVI','Season 16']}
grey=lambda a:np.where(a<0,0,a).astype(float)@[.299,.587,.114]
def level(a):
    "likeness of pixels two apart; share brighter than 64; grain; cut (lost pixels left out)"
    g=grey(a);m=a[...,0]>=0;c=[]
    for x,y,p,q in((g[:,2:],g[:,:-2],m[:,2:],m[:,:-2]),(g[2:],g[:-2],m[2:],m[:-2])):k=p&q;c.append(np.corrcoef(x[k],y[k])[0,1])
    n=G(m.astype(float),2)+1e-3;s=(G(g*m,2)/n)[m];v=a[m];return np.mean(c),(g[m]>64).mean(),1-s.var()/g[m].var(),((v<16)|(v>239)).mean()
def crop(a,w,h):
    "middle of the picture in the wanted shape, then the wanted size"
    H0,W0=a.shape[:2];f=min(W0/w,H0/h);cw,ch=int(w*f),int(h*f);x,y=(W0-cw)//2,(H0-ch)//2
    return np.asarray(Image.fromarray(a[y:y+ch,x:x+cw]).resize((w,h),Image.LANCZOS)).astype(float)
def hue(a,t):
    "turns the colours by t (0 to 1) round the grey axis"
    c,s=np.cos(2*np.pi*t),np.sin(2*np.pi*t);k=1/3;q=3**-.5;M=np.array([[c+k*(1-c),k*(1-c)-q*s,k*(1-c)+q*s],[k*(1-c)+q*s,c+k*(1-c),k*(1-c)-q*s],[k*(1-c)-q*s,k*(1-c)+q*s,c+k*(1-c)]]);return np.clip(a@M.T,0,255)
stretch=lambda a:np.clip((a-np.percentile(a,2))/(np.percentile(a,98)-np.percentile(a,2)+1e-6)*255,0,255)
def nine(a,n):
    k=-np.ones((3,3));k[1,1]=9
    for _ in range(n):a=np.clip(np.stack([correlate(a[...,i],k,mode='nearest') for i in range(3)],2),0,255)
    return a
def lines(a,r,p):
    "only the strongest edges on black, half of their pixels missing, coloured speckle"
    a=stretch(a);e=np.stack([np.hypot(G(a[...,i],p['s'],order=(0,1)),G(a[...,i],p['s'],order=(1,0))) for i in range(3)],2);e=e/np.percentile(e,97)
    return np.clip(255*e**p['g']*(r.random(a.shape[:2])<p['keep'])[...,None]*r.uniform(0,2.4,a.shape)-p['off'],0,255)
def sharp(a,r,p):
    "contrast raised until large parts are black or white, noise, then the 3 x 3 filter several times"
    q=np.stack([G(stretch(a)[...,i],p['s']) for i in range(3)],2);return nine(np.clip((q-np.median(q))*p['c']+p['mid'],0,255)+r.normal(0,p['n'],a.shape),p['k'])
def dots(a,r,p):
    "random dots, denser where the picture is lighter; three levels in each colour"
    d=(stretch(a)/255)**p['g']*p['d'];u=r.random(a.shape[:2])[...,None]*.7+.3*r.random(a.shape);return np.where(u<d*.5,255.,np.where(u<d,128.,0.))
def dark(a,r,p):
    "every second row lost, dark dots"
    b=(stretch(a)/255)**p['g']*p['d'];b=b[::2];return np.where(r.random(b.shape)<b,r.uniform(60,255,b.shape),r.uniform(0,p["low"],b.shape))
def coarse(a,r,p):
    b=np.clip((hue(stretch(a),r.uniform(.2,.8))-128)*p['c']+128+r.normal(0,p['n'],a.shape),0,255);return np.round(b/255*(p['l']-1))/(p['l']-1)*255
few=coarse
def small(a,r,p):b=coarse(a,r,p);b[r.random(a.shape[:2])<p['lost']]=-1;return b
# kind -> two recipes: function, sizes (width, height), strength
REC={'sharpened':[(lines,[(250,250),(512,512),(384,376),(332,332)],dict(s=.8,g=1.6,keep=.6,off=12)),(sharp,[(700,299),(372,318),(449,449)],dict(s=1.,c=3.,mid=40,n=8,k=2))],
 'sparse dots':[(dots,[(383,288),(383,376)],dict(g=2.,d=.4)),(dark,[(500,496)],dict(g=3.,d=.24,low=15))],
 'few colours':[(few,[(512,512),(699,299),(365,271),(240,208)],dict(n=125,l=3,c=1.3))]*2,'very small':[(small,[(78,92),(83,76),(100,61)],dict(n=45,l=4,c=1.3,lost=.12))]*2}
def nothing(k,r):
    "pictures without a subject"
    n=600
    if k=='sharpened':f=np.hypot(np.fft.fftfreq(n)[:,None],np.fft.fftfreq(n)[None]);f[0,0]=1;a=np.stack([np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))/f**1.8).real for _ in range(3)],2)
    elif k=='sparse dots':f=np.hypot(np.fft.fftfreq(n)[:,None],np.fft.fftfreq(n)[None]);f[0,0]=1;a=np.stack([np.fft.ifft2(np.fft.fft2(r.normal(size=(n,n)))/f**2.2).real]*3,2)
    elif k=='few colours':
        a=np.zeros((n,n,3))
        for _ in range(60):i,j,h,w=r.integers(0,560),r.integers(0,560),r.integers(20,200),r.integers(20,200);a[i:i+h,j:j+w]=r.integers(0,256,3)
    else:a=np.cumsum(r.normal(size=(n,1,3)),0)+.3*np.cumsum(r.normal(size=(1,n,3)),1)
    return stretch(a).astype(np.uint8)
def deal():
    ids=[r['id'] for r in rows('known.tsv')];p=np.random.default_rng(1).permutation(len(ids));return {ids[j]:(list(KIND)[i//10],i%10) for i,j in enumerate(p)}
def make():
    use={r['id']:r['file'] for r in rows('chosen.tsv')};D={}
    todo=[(i,k,n) for i,(k,n) in deal().items()]+[('none-'+str(j),k,10+j) for j,k in enumerate(KIND)]
    for i,k,n in todo:
        r=np.random.default_rng(100+sorted(x[0] for x in todo).index(i));f,sizes,p=REC[k][n%2];a=nothing(k,r) if i.startswith('none') else np.asarray(Image.open(S+'raw/'+use[i]).convert('RGB'))
        w,h=sizes[n//2%len(sizes)]
        if a.shape[0]>a.shape[1]*1.15 and w>h:w,h=h,w   # upright pictures stay upright
        D[i]=(k,{'coarse':'few'}.get(f.__name__,f.__name__),np.round(f(crop(a,w,h),r,p)).astype(np.int16))
    return D
def versions(a):
    m=(a[...,0]>=0).astype(float);b=np.where(a<0,0,a).astype(float);h,w=m.shape;s=1 if max(h,w)<120 else 2;k=max(1,-(-500//max(h,w)))
    up=lambda x,k,q=Image.NEAREST:np.asarray(Image.fromarray(x.astype(np.uint8)).resize((w*k,h*k),q))
    n=G(m,s)+1e-3;q=np.stack([G(b[...,i],s)/n for i in range(3)],2);g=q@[.299,.587,.114];e=(np.argsort(np.argsort(g.ravel()))/g.size*255).reshape(h,w);q=q/max(np.percentile(q,99.5),1)*255
    q,e=up(np.clip(q,0,255),k,Image.BICUBIC),up(np.repeat(e[...,None],3,2),k,Image.BICUBIC);wide=w>1.5*h
    return up(b,k),np.concatenate([q,np.full((12,q.shape[1],3) if wide else (q.shape[0],12,3),90,np.uint8),e],0 if wide else 1)
def turn(a,t):
    a=a[:,::-1] if t=='mirrored' else np.rot90(a,int(t[7:])//90) if t.startswith('turned') else a;return a
if __name__=='__main__':
    D=make()
    if sys.argv[2]=='level':
        for k,n in KIND.items():
            c=np.array([level(Z[x]) for x in n]);q={i:level(v[2]) for i,v in D.items() if v[0]==k and not i.startswith('none')};a=np.array(list(q.values()));print('\n'+k)
            for j,t in enumerate(('likeness','lit','grain','cut')):
                lo,mi,hi,w=c[:,j].min(),np.median(c[:,j]),c[:,j].max(),np.median(a[:,j]);ok=lo<=w<=hi and (j<2 or w>=mi-.05);print(f"  {t:9} composites {lo:.2f} to {hi:.2f}, middle {mi:.2f}; known {a[:,j].min():.2f} to {a[:,j].max():.2f}, middle {w:.2f}  {'met' if ok else 'NOT MET'}")
            for f in dict.fromkeys(v[1] for v in D.values() if v[0]==k):print('   ',f,'middle',*['%.2f'%x for x in np.median([q[i] for i in q if D[i][1]==f],0)])
            for x,v in zip(n,c):print('   ',x,*['%.2f'%y for y in v])
    else:
        os.makedirs(S+'made',exist_ok=True);out=[]
        for i,v in D.items():np.save(S+f'made/{i}.npy',v[2])
        ids=list(D)
        for v in range(3):
            r=np.random.default_rng(50+v);o=r.permutation(len(ids));d=S+f'set{v+1}/';os.makedirs(d)
            for n,j in enumerate(o,1):
                i=ids[j];t=['as it is','mirrored','turned '+str([90,180,270][j%3])][(j+v)%3];A,B=versions(np.ascontiguousarray(turn(D[i][2],t)))
                for x,s in((A,'a'),(B,'b')):Image.fromarray(np.ascontiguousarray(x)).save(d+f'{n:02d}{s}.png')
                out.append([v+1,f'{n:02d}',i,D[i][0],D[i][1],t])
        with open(H+'key.tsv','w') as f:f.write('viewer\tnumber\tid\tkind\trecipe\tturned\n');[f.write('\t'.join(map(str,x))+'\n') for x in out]
