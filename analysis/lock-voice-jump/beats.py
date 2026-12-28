"""beats.py LOCKVIDEO : second step, written after right_jump.txt showed that the voice hides the right side from 26 to 34.5 s, so only the moments at which pieces change can be compared.
Rule: a change is the first moment where the sound departs from the sound one beat earlier, after at least 0.2 s of agreement (1.5 ms steps). The beat length is fitted on the changes from 36 to 400 s ONLY; the changes before the voice are then laid on that beat.
Said before running: with a jump of 0.149 s as on the left the changes before the voice lie 0.149 s late (0.605 of a beat, or 0.395 early); without a jump they lie within 0.01 s of the beat. Control: the same with the cut at 100, 150, 200, 250 and 300 s."""
import sys, subprocess, numpy as np
sr = 8000; a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-t", "420", "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, "f4").reshape(-1, 2)[:, 1].astype(float)
P = 160/650; p = P*sr; x = np.arange(len(a)); d = a[int(p)+1:]-np.interp(x[int(p)+1:]-p, x, a); w = 12; e = np.sqrt(np.add.reduceat(d[:len(d)//w*w]**2, np.arange(0, len(d)//w*w, w))/w); t = (np.arange(len(e))*w+int(p)+1)/sr
s = np.sqrt(np.add.reduceat(a[int(p)+1:][:len(e)*w]**2, np.arange(0, len(e)*w, w))/w); lv = np.median(s); bad = e > .25*lv; run = 0; C = []
for i, b in enumerate(bad):
    if b:
        if run*w/sr >= .2 and bad[i:i+30].mean() > .5: C.append(t[i])
        run = 0
    else: run += 1
C = np.array(C); C = C[(C < 25.8) | (C > 35)]; print(len(C), "changes; before the voice:", C[C < 26].round(3).tolist())
def fit(c, per=np.linspace(P*.9995, P*1.0005, 4001)):
    z = np.abs(np.exp(2j*np.pi*c[:, None]/per).mean(0)); k = z.argmax(); q = per[k]; return q, np.angle(np.exp(2j*np.pi*c/q).mean())/2/np.pi*q, z[k]
def off(c, q, f): return (c-f+q/2) % q-q/2
q, f, z = fit(C[C > 35]); o = off(C[C > 35], q, f); print(f"beat fitted after the voice: {q:.6f} s (160/650 = {P:.6f}), steadiness {z:.3f}, usual miss {np.median(abs(o))*1000:.1f} ms, {len(o)} changes")
b = off(C[C < 26], q, f); print("before the voice, against that beat, ms:", (b*1000).round(1).tolist(), "| middle", round(float(np.median(b))*1000, 1), "| predicted by a jump as on the left:", round((.149-q)*1000, 1), "(the same as +149.0) or, the other way,", round((q-.149)*1000, 1))
for cut in (100, 150, 200, 250, 300):
    q2, f2, z2 = fit(C[C > cut]); m = C[(C > cut-60) & (C < cut) & (C > 35)]; print("control, cut at", cut, "s:", len(m), "changes before it, middle", round(float(np.median(off(m, q2, f2)))*1000, 1), "ms")
