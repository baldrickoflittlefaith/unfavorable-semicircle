exec(open('d1.py').read().split('its=[]')[0])
def strm(k,off=1500):
    a=g(k)['a']
    mono=a.shape[1]==1 or np.abs(a[:,0]-a[:,1]).max()<1e-4
    s=a[off:,0] if mono else a[off:].reshape(-1)
    return s[:np.nonzero(np.abs(s)>0.012)[0][-1]+1]
def grey(s,w,sc=1,st=0,en=None,name=None):
    p=draw(s[st:en],w,scale=sc);
    if name:p.save(name);print(name,p.size)
    return p
def rgb(s,w,sc=1,st=0,en=None,name=None,flip=False):
    v=s[st:en];lo,hi=np.percentile(v,[1,99]);u=(np.clip((v-lo)/(hi-lo),0,1)*255).astype('u1')
    R=len(u)//w;im=u[:R*w].reshape(R,w//3,3)
    if flip:im=im[::-1]
    p=Image.fromarray(im).resize((w//3*sc,R*sc),0)
    if name:p.save(name);print(name,p.size)
    return p
def row(ims,name):
    W=sum(i.width+8 for i in ims);s=Image.new('RGB',(W,max(i.height for i in ims)),(90,90,120));q=0
    for i in ims:s.paste(i.convert('RGB'),(q,0));q+=i.width+8
    s.save(name);print(name,s.size)
if __name__=='__main__':
    s=strm('2f4171f0');print(len(s))
    grey(s,768,1,name='c2f_768.png')
    row([rgb(s,768,3,st=k) for k in(0,)],'c2f_rgb.png')
    t=strm('0ab8597b');row([grey(t,246,2),grey(t,600,1),rgb(t,600,2)],'c0ab.png')
