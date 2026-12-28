exec(open('pf.py').read())
x=np.fromfile('harv.f32','<f4')
P=44100/625
def px(x,P,how='mean',ph=0):
    e=(ph+np.arange(int((len(x)-ph)/P))*P).round().astype(int)
    if how=='mean': return np.add.reduceat(x[:e[-1]],e[:-1])/np.diff(e)
    return np.sqrt(np.add.reduceat(x[:e[-1]]**2,e[:-1])/np.diff(e))
v=px(x,P);r=px(x-0,P,'rms');print(len(v))
for i in range(0,len(v)-6000,12000):
    s=score(v[i:i+12000],60,900);print(i,[round(float(q),2) for q in s],end=' | ')
a=acf(v[18000:42000],1500);j=np.argsort(-a[40:])[:12]+40;print();print([(int(q),round(float(a[q]),2)) for q in j])
w=int(j[0])
row=[]
for ww in(w-1,w,w+1): row.append(draw(v,ww,rows=850))
W=sum(i.width+8 for i in row);s=Image.new('L',(W,850),90);q=0
for i in row:s.paste(i,(q,0));q+=i.width+8
s.save('h2.png');print(w,s.size)
