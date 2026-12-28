"""seams.py WORK : does FORM n+1 begin where FORM n ends? Joins, and the wave across the seam."""
import sys; import numpy as np; from scipy.fft import rfft,irfft
W=sys.argv[1]; S=5160; SR=44100
R=[]
for i in range(3):
    x=np.load(f'{W}/raw_form{i}.npz')['x']; z=np.load(f'{W}/path_form{i}.npz'); a=np.abs(x); nz=np.flatnonzero(a>1e-3); R.append((x[:400000].astype(float),x[-400000:].astype(float),len(x),int(z['p']),z['pos'],z['q'])); print('FORM',i,'samples',len(x),'sound from',nz[0],'to',nz[-1]+1,'; first join at',int(z['p']),'; last place used',z['q'][-1],'; pieces',len(z['pos']))
for i in (0,1):
    n=R[i][2]; print('FORM %d -> %d: joins would come at %d if the videos were one sound cut at the file end; they come at %d'%(i,i+1,(R[i][3]-n)%S,R[i+1][3]))
    e=R[i][1]; b=R[i+1][0]; best=[]
    for L in (300,600,1200,2400,4800):                       # the end of one against the start of the next, at every overlap/lead
        q=e[-L-2000:-2000]; N=1<<17; h=b[:60000]; r=irfft(np.conj(rfft(q,N))*rfft(h,N),N)[:len(h)-L+1]; c=np.r_[0,np.cumsum(h*h)]; r=r/np.sqrt((c[L:]-c[:-L])*(q@q)+1e-9); k=int(r.argmax()); q=q[::-1]; r2=irfft(np.conj(rfft(q,N))*rfft(h,N),N)[:len(h)-L+1]/np.sqrt((c[L:]-c[:-L])*(q@q)+1e-9); best.append('%d: %.3f at %d (reversed %.3f)'%(L,r[k],k,r2.max()))
    print('   wave of its end in the next start, by length:',' | '.join(best))
# the loop: FORM 0's end and FORM 1's start in FORM 1 around 686.77 s
a,b=[np.load(f'{W}/form{i}.npy')[0].astype(float) for i in (0,1)]; m0=9275495; m1=30286378
print('loop phase: FORM 0 runs to',len(a)-m0,'(FORM 1 time, samples), FORM 1 starts at the place it comes back at',m1,'; gap %d samples = %.4f s'%(m1-(len(a)-m0),(m1-(len(a)-m0))/SR))
