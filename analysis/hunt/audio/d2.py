exec(open('d1.py').read().split('its=[]')[0])
for k in['caf5ccfe','06c77a84','d7eb3980']:
    x,o=tr(g(k)['a'][:,0]); y=x-x.mean()
    F=np.abs(np.fft.rfft(y[6200:12300]*np.hanning(6100)));fr=np.fft.rfftfreq(6100)
    t=np.argsort(-F)[:12];print(k,[(round(1/fr[i],3) if i else 0,round(F[i])) for i in t])
    a=acf(x[6200:12300],1000);print([ (l,round(a[l],2)) for l in(3,4,16,24,47,48,49,96,144,192,240,288,384,480,960)])
    h,e=np.histogram(x[6200:12300],20);print(h,e.round(2)[[0,-1]])
ims=[]
for k,s0 in[('caf5ccfe',0),('d7eb3980',0),('06c77a84',0)]:
    x,o=tr(g(k)['a'][:,0])
    lo,hi=np.percentile(x[:12400],[.5,99.5]);u=(np.clip((x-lo)/(hi-lo),0,1)*255).astype('u1')
    for off in(0,1,2):
        v=u[off:];R=len(v)//48;im=Image.fromarray(v[:R*48].reshape(R,16,3))
        ims.append(im.resize((16*8,R*4),0))
W=sum(i.width+8 for i in ims);s=Image.new('RGB',(W,max(i.height for i in ims)),(90,90,90));q=0
for i in ims:s.paste(i,(q,0));q+=i.width+8
s.save('brief_rgb.png');print(s.size)
