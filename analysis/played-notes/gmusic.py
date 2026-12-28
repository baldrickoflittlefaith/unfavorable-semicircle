"""Music for the gate, made another way than synth.py: a MIDI file played by FluidSynth with recorded instruments, then changed in speed, made too loud, compressed and mixed with noise."""
import subprocess, struct, os, numpy as np
from scipy.signal import butter, sosfilt
def midi(fn, notes, prog, bpm):
    ev = [(0, bytes([0xC0 | c, p])) for c, p in prog.items()]
    for s, l, k, c, v in notes: ev += [(int(s * 480), bytes([0x90 | c, k, v])), (max(int(s * 480) + 1, int((s + l) * 480) - 5), bytes([0x80 | c, k, 0]))]
    ev.sort(key=lambda t: (t[0], t[1][0] & 0xF0 != 0x80)); b = b'\0\xff\x51\3' + int(6e7 / bpm).to_bytes(3, 'big'); t = 0
    def vl(n):
        o = [n & 127]; n >>= 7
        while n: o.append(n & 127 | 128); n >>= 7
        return bytes(o[::-1])
    for a, m in ev: b += vl(a - t) + m; t = a
    b += b'\0\xff\x2f\0'; open(fn, 'wb').write(b'MThd' + struct.pack('>IHHH', 6, 0, 1, 480) + b'MTrk' + struct.pack('>I', len(b)) + b)
def compose(r, beats):
    """a tune over broken chords, major or minor, three or four beats to the bar"""
    sc = [0, 2, 4, 5, 7, 9, 11] if r.random() < .5 else [0, 2, 3, 5, 7, 8, 10]; key = int(r.integers(48, 60)); bar = int(r.choice([3, 4])); deg = lambda d: key + 12 * (d // 7) + sc[d % 7]; N = []; prog = [0] + list(r.integers(0, 7, 7)); m = 9
    motif = [(float(l), int(j)) for l, j in zip(r.choice([.5, 1, 1, 1.5], 6), r.integers(-2, 3, 6))]; t = 0.; i = 0
    while t < beats:
        l, j = motif[i % 6]; m = int(np.clip(m + (j if r.random() < .7 else r.integers(-3, 4)), 5, 17)); i += 1
        if r.random() > .1: N.append((t, l, deg(m), 0, int(r.integers(70, 115))))
        t += l
    style = r.integers(3)
    for b in range(0, int(beats), bar):
        c = prog[(b // bar) % 8]; N.append((b, bar * .9, deg(c) - 12, 1, 90))
        if style == 0:
            for k in range(bar * 2): N.append((b + k / 2, .5, deg(c + [0, 2, 4, 2][k % 4]), 2, 65))
        elif style == 1:
            for k in range(1, bar): N += [(b + k, .8, deg(c + q), 2, 60) for q in (0, 2, 4)]
        if r.random() < .1 and b: N.append((b, 1, deg(c) + 1, 2, 50))
    dr = r.random() < .5
    if dr:
        for b in range(int(beats)): N += [(b, .2, 36 if b % bar == 0 else 38, 9, 90), (b, .2, 42, 9, 60), (b + .5, .2, 42, 9, 50)]
    return N, {0: int(r.choice([0, 4, 6, 11, 16, 19, 22, 24, 40, 42, 48, 52, 56, 60, 65, 68, 71, 73, 80, 81])), 1: int(r.choice([32, 33, 43, 58, 0])), 2: int(r.choice([0, 6, 19, 24, 25, 48, 61, 21]))}
def make(seed, tmp, sf, FS=22050):
    r = np.random.default_rng([seed, 2026]); sec = float(r.choice([20, 45, 90, 150])); bpm = int(r.integers(70, 170)); n, pr = compose(r, sec * bpm / 60); f = f'{tmp}/m{seed}'; run = lambda *a: subprocess.run(a, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    midi(f + '.mid', n, pr, bpm); run('fluidsynth', '-ni', '-F', f + '.wav', '-r', str(FS), sf, f + '.mid'); how = f'{sec:.0f} s, {bpm} beats a minute'
    if r.random() < .3: q = float(r.choice([1.3, 2, 4])); run('rubberband', '-t', str(q), f + '.wav', f + 'b.wav'); os.replace(f + 'b.wav', f + '.wav'); how += f', tempo alone {q} times slower'
    rd = lambda p: np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', p, '-f', 'f32le', '-'], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL).stdout, '<f4').reshape(-1, 2).mean(1).astype(float)
    x = rd(f + '.wav'); x = x / x.std(); g = float(r.choice([0, 3, 10, 100])); w = float(r.choice([0, .3, 1])); c = float(r.choice([0, 1500, 4000]))
    if c: x = sosfilt(butter(6, c / (FS / 2), output='sos'), x)
    if w: x = x + w * r.standard_normal(len(x))
    if g: x = np.clip(x / x.std() * g, -1, 1)
    how += f', {g:.0f} times too loud, noise {w}, cut at {c:.0f} Hz'; kb = int(r.choice([0, 16, 32]))
    if kb:
        (np.clip(x / np.abs(x).max() * .8, -1, 1) * 32767).astype('<i2').tofile(f + '.s16'); run('ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 's16le', '-ar', str(FS), '-ac', '1', '-i', f + '.s16', '-c:a', 'libmp3lame', '-b:a', f'{kb}k', f + '.mp3')
        x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f + '.mp3', '-f', 'f32le', '-'], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL).stdout, '<f4').astype(float); how += f', MP3 of {kb} kbit/s'
    sp = float(np.round(2 ** r.uniform(-.5, 5), 2)); how += f', played {sp} times slower'
    for e in ('.mid', '.wav', '.s16', '.mp3'):
        if os.path.exists(f + e): os.remove(f + e)
    return x, FS / sp, how
