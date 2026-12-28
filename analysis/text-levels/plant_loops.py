"""plant_loops.py: does judge() name N and the text of loops made here? Steps with an even blur, or smooth, at three gains, with noise of 0.1 characters."""
import sys, numpy as np, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); import loops as L
rng = np.random.default_rng(1)
for txt in ("GREET", "GAP", "MOON", "stabilitory...hold...", "THERE IS ALWAYS MORE ", "HELLO WORLD ", "WAIT FOR ME"):
    for kind in ("step", "blurred", "smooth"):
        for gain in (1, .34):
            v = (np.array([ord(a) for a in txt])-128)/128*gain; N = len(v); off = rng.uniform(0, 1); M = 5040; t = (np.arange(M)/M*N+off*N) % N
            if kind != "smooth": y = v[t.astype(int)]
            else: F = np.fft.rfft(v)/N; y = np.real(sum((1 if k == 0 or 2*k == N else 2)*F[k]*np.exp(2j*np.pi*k*t/N) for k in range(len(F))))
            c = np.fft.rfft(y)/M; c = c[:121]
            if kind == "blurred": c = c*np.exp(-.5*(2*np.pi*np.arange(121)/N*.45)**2)
            se = np.full(121, .02/128*gain); c = c+se*(rng.normal(size=121)+1j*rng.normal(size=121))/1.4*np.r_[0, np.ones(120)]
            r, H = L.judge(c, se, 300); print(repr(txt), kind, gain, "last overtone", H, "|", *[(round(z[0], 4),)+z[1:] for z in r[:3]], flush=True)
