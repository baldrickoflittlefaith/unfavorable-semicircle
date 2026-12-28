"""3a: does the hiss's top edge at 2500 Hz stay put while the tones move? python edge.py WORK > edge.txt    Level 2550-2700 Hz against 2300-2450 Hz, and the steepest fall between 2000 and 3000 Hz, for low, middle and high tones."""
import sys,json,numpy as np; M=json.load(open("main.json")); R=8820
for lo,hi in ((40,100),(100,180),(180,500)):
    A=0
    for nm in M:
        x=np.load(sys.argv[1]+"/avg_%s.npz"%nm)["avg"].astype(float)
        for q in M[nm]:
            if lo<=q["f"]<hi:
                for i in range(int(q["a"]*R),int(q["b"]*R)-4096,2048): A=A+np.abs(np.fft.rfft(x[i:i+4096]*np.hanning(4096)))**2
    f=np.fft.rfftfreq(4096,1/R); d=10*np.log10(A); c=np.convolve(d,np.r_[np.ones(20),-np.ones(20)]/20,"same"); k=(f>2050)&(f<2950)&(abs(f-2500)<430); l=lambda a,b: np.median(d[(f>a)&(f<b)]); print("tones %d to %d Hz: drop %.1f dB; steepest fall at %.0f Hz"%(lo,hi,l(2300,2450)-l(2550,2700),f[k][np.abs(c[k]).argmax()]))
