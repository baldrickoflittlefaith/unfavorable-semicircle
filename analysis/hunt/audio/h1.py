exec(open('d6.py').read().split("if __name__")[0]) if 0 else exec(open('pf.py').read())
x=np.fromfile('harv.f32','<f4')[44100*30:44100*66]
F=np.abs(np.fft.rfft(x*np.hanning(len(x))))**2;f=np.fft.rfftfreq(len(x),1/44100)
for a,b in((0,20),(20,100),(100,300),(300,1000),(1000,3000),(3000,8000),(8000,22050)):
    m=(f>=a)&(f<b);print(a,b,(F[m].sum()/F.sum()).round(4),'top',f[m][np.argsort(-F[m])[:6]].round(2))
a=acf(x[::1],40000);i=np.argsort(-a[8000:])[:12]+8000;print([(int(j),round(float(a[j]),3)) for j in i])
j=np.argsort(-a[20:3000])[:10]+20;print([(int(q),round(float(a[q]),3)) for q in j]);print(np.diff(x[100000:100600])[:40].round(3))
