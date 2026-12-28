"""s15flat.py WORK PROJECT > s15flat.txt: test N3, was the batch of season 15 filtered? Level in dB against the mean of 430 to 4,300 Hz."""
import sys; src = open(__file__.replace("s15flat", "s15match2")).read().split("T = psd(cl)")[0].replace('__file__.replace("s15match2"', '__file__.replace("s15flat"'); exec(src)
f0 = np.arange(1025)*44100/2048; w = (f0 > 5000) & (f0 < 17000); db = lambda s: 10*np.log10(s/s[20:200].mean()); mid = lambda x: act(x)[int(len(act(x))*.2):int(len(act(x))*.9)]
H = (430, 1500, 3000, 5000, 7000, 9000, 11000, 13000, 15000, 17000, 18000); print("sound\tmean 5-17 kHz\t"+"\t".join(map(str, H)))
def show(n, x): d = db(psd(mid(x))); print(n, "%+.2f" % d[w].mean(), *["%.1f" % d[int(h/44100*2048)] for h in H], sep="\t"); return d[w].mean()
C = [show("ours_%s-%s" % (q, k), aac(D.LAW[k][B[q]], 1)) for q in ("jpeg1", "jpeg2") for k in ("ulaw", "plain", "alaw")]
v = show("657683", ul); show("183263", G("183263")); show("192733", G("192733")); print("657683 against the mean of the controls: %+.2f dB" % (v-np.mean(C)))
