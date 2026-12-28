# Which row widths fit the third channel's videos? Compares each pixel with the one n places later.
# A real width shows as a narrow peak standing above its neighbours.
# Run from the project folder: python3 analysis/third-channel/widths.py DIR > analysis/third-channel/widths.txt
import numpy as np,sys
for n in "port run node coef neo azo-0 azo-1 azo-2 azo-3 azo-4 diff cfo gen root form-0 form-1 form-2".split():
    a=np.fromfile(f"{sys.argv[1]}/{n}.rgb",np.uint8).reshape(-1,3).astype(np.float32); N=len(a)
    rep=float((a[1:]==a[:-1]).all(1).mean()); a-=a.mean(0); M=2**int(np.ceil(np.log2(2*N)))
    ac=sum(np.fft.irfft(np.abs(np.fft.rfft(a[:,c],M))**2)[:N//4] for c in range(3)); ac/=ac[0]; ac*=N/(N-np.arange(len(ac)))
    hi=min(3000,len(ac)-12); L=np.arange(12,hi); pk=[(ac[l]-(ac[l-10:l-4].mean()+ac[l+5:l+11].mean())/2,l) for l in L if ac[l]==ac[l-4:l+5].max()]
    pk.sort(reverse=True); print(f"{n}: {N} frames, {rep:.0%} the same as the frame before; best widths:",", ".join(f"{l} ({p:.3f} above its neighbours)" for p,l in pk[:5]))
