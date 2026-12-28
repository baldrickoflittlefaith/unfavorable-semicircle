"""gate.py WORK SOUNDFONT TALK K N: made sounds of the gate, share K of N. WORK: folder for temporary files. TALK: folder of recorded talk (Buckeye corpus, s01.zip and so on). Seeds from 5000, not used in building."""
import sys, os, io, zipfile, wave, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from notes import *; from synth import *; import gmusic, nonmusic, measure
W, SF, TALK, K, N = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
def talk(r, d):
    z = zipfile.ZipFile(f"{TALK}/s{int(r.integers(1, 41)):02d}.zip"); q = sorted(n for n in z.namelist() if n.endswith('.zip')); y = zipfile.ZipFile(io.BytesIO(z.read(q[int(r.integers(len(q)))]))); w = wave.open(io.BytesIO(y.read([n for n in y.namelist() if n.endswith('.wav')][0]))); sr = w.getframerate()
    w.setpos(int(r.integers(0, max(1, w.getnframes() - int(d * sr))))); return resample_poly(np.frombuffer(w.readframes(int(d * sr)), '<i2').astype(float), FS, sr)
def freetones(r, d):
    m = int(r.integers(4, 30)); F = 100 * 2 ** r.uniform(0, 3.5, m); ev = []; t = 0
    while t < d:
        l = r.uniform(.15, .8); ev += [(t, l, f, 1) for f in r.choice(F, r.integers(1, 3))]; t += l
    return render(ev, r, d, drums=bool(r.integers(2)), vib=0)
def loss(y, r, tmp):
    sp, ga, no, cu = float(r.choice([1, 1.5, 2, 4, 10])), float(r.choice([0, 3, 30, 100])), float(r.choice([0, .3, 1])), float(r.choice([0, 1000, 3000])); x, fs = harm(y, r, speed=sp, gain=ga, noise=no, cut=cu); how = f'played {sp:g} times slower, {ga:g} times too loud, noise {no:g}, cut at {cu:g} Hz'; kb = int(r.choice([0, 16, 32]))
    if kb:
        (np.clip(x / np.abs(x).max() * .8, -1, 1) * 32767).astype('<i2').tofile(tmp + '.s16'); a = dict(stdin=subprocess.DEVNULL, check=True)
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 's16le', '-ar', str(FS), '-ac', '1', '-i', tmp + '.s16', '-c:a', 'libmp3lame', '-b:a', f'{kb}k', tmp + '.mp3'], **a)
        x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', tmp + '.mp3', '-f', 'f32le', '-'], stdout=subprocess.PIPE, **a).stdout, '<f4').astype(float); how += f', MP3 of {kb} kbit/s'; os.remove(tmp + '.s16'); os.remove(tmp + '.mp3')
    return x, fs, how
J = [('music', 40), ('file', 30), ('text', 10), ('talk', 15), ('hum', 5), ('onebuzz', 5), ('whistle', 10), ('noise', 5), ('freetones', 20), ('10', 10), ('14', 10)]; J = [(k, i) for k, n in J for i in range(n)]
DONE = set(sys.argv[6:]) # numbers in J already measured before the fault of December 26
for j, (k, i) in list(enumerate(J))[K::N]:
    if str(j) in DONE: continue
    if k == 'music': x, fs, how = gmusic.make(5000 + i, W, SF)
    else:
        r = np.random.default_rng([5000 + j, 9]); d = float(r.choice([15, 30, 60, 120])); y = np.zeros(1)
        while len(y) < 3 * FS or np.std(y) == 0: y = talk(r, d) if k == 'talk' else freetones(r, d) if k == 'freetones' else nonmusic.made(k, r, d)
        q = r.bit_generator.state; x, fs, how = loss(y, r, f'{W}/g{j}')
        if not np.isfinite(x).all() or np.ptp(x) == 0: r.bit_generator.state = q; x, fs, how = loss(y - y.mean(), r, f'{W}/g{j}'); how = 'mean taken off, ' + how
        how = f'{d:g} s, ' + how
    for m, s, t, st in measure.run(f"{'M' if k == 'music' else 'X'} {k}-{i}", (x / np.abs(x).max() * 30000).astype(np.int16)[:, None], fs): print(line(m, s) + '\t' + how, flush=True)
