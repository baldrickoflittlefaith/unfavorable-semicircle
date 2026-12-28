"""spectrum.py WORK > spectrum.txt: detector P. Also writes vox_spectrum.npy (random bytes as VOX, coded as AAC)."""
import sys, glob, os; src = open(__file__.replace("spectrum", "s15match2")).read().split("G = lambda q")[0].replace('__file__.replace("s15match2"', '__file__.replace("spectrum"').replace("W, P = sys.argv[1:3]", "W = sys.argv[1]"); sys.argv.append("."); exec(src)
import detect as D
if __name__ == "__main__":
    np.save(D.H+"/vox_spectrum.npy", D.spec(aac(dec(B["random"], 0), 1), 44100)); print("sound\tP dB"); o = []
    for f in glob.glob(W+"/snd/*.npy"):
        n = os.path.basename(f)[:-4]
        if n.startswith("no_") or "-clear" in n: o.append((D.P(np.load(f)/32768., 44100), n))
    for v, n in sorted(o): print("%s\t%.2f" % (n, v))
