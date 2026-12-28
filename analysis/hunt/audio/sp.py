import numpy as np;from PIL import Image
def spec(v,N=1024,hop=None,W=1500,fmax=1.0):
    hop=hop or max(1,(len(v)-N)//W);i=np.arange(0,len(v)-N,hop);w=np.hanning(N)
    S=np.empty((N//2,len(i)),'f4')
    for a in range(0,len(i),2000):
        S[:,a:a+2000]=np.abs(np.fft.rfft(v[i[a:a+2000][:,None]+np.arange(N)]*w,axis=1))[:,:N//2].T
    S=np.log10(S+1e-3);S=S[:int(N//2*fmax)][::-1]
    lo,hi=np.percentile(S,[5,99.7]);return Image.fromarray((np.clip((S-lo)/(hi-lo),0,1)*255).astype('u1'))
if __name__=='__main__':
    v=np.load('harv_px.npy');print(len(v)/44100)
    s=int(12374*625);ims=[spec(v),spec(v[s:s+44100*20]),spec(v[s:s+44100*4],512)]
    H=sum(i.height+6 for i in ims);S=Image.new('L',(max(i.width for i in ims),H),90);y=0
    for p in ims:S.paste(p,(0,y));y+=p.height+6
    S.save('harv_spec.png');print(S.size)
