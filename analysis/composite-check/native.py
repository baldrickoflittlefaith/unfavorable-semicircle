"""One picture at its own pixel grid against a list of video colours. analyse() is used by known.py and check.py."""
import sys; sys.path.insert(0, "analysis/composite-check")
from lib import *
def spans(i):
    """[2,3,4,9] -> 2-4, 9"""
    i = np.asarray(i); c = np.flatnonzero(np.diff(i) != 1) + 1; return [(int(a[0]), int(a[-1])) for a in np.split(i, c)] if len(i) else []
def analyse(P, ok, V, name="", stands=None, F=None, turns=None):
    """V: colours. stands: for a list with repeats taken out, the number of frames each colour stands for."""
    F = F or Finder(bright(V)); d = turns or direction(P, ok, F); s = sorted(range(8), key=lambda k: -d[k][0]); k = s[0]; R = dict(name=name, size=[P.shape[1], P.shape[0]], colours=len(V))
    R["direction"] = dict(best=TURNS[k], inverted=d[k][1] < 0, score=round(d[k][0], 3), second=TURNS[s[1]], second_score=round(d[s[1]][0], 3)); R["recognised"] = d[k][0] >= .9 and d[k][0] - d[s[1]][0] >= .1
    Q, o = turn(P, k), turn(ok, k); at, sc = follow(Q, o, F, V, d[k][2], -1 if d[k][1] < 0 else 1); sg = -1 if d[k][1] < 0 else 1; R["blank_rows"] = []
    for r in range(len(Q)):                                               # F9: a row of one single colour that the video does not have there
        i = at[r][at[r] >= 0]
        if len(i) > .9 * Q.shape[1] and Q[r].std(0).max() < .5 and np.median(np.abs((255 - Q[r] if sg < 0 else Q[r])[at[r] >= 0] - V[i]).max(1)) > 24: at[r] = -1; R["blank_rows"].append(r)
    R["blank_rows"] = spans(R["blank_rows"]); m = at >= 0; x, v = Q[m], V[at[m]]
    if d[k][1] < 0: x = 255 - x
    rows = np.nonzero(m)[0]; R["order"] = verdict(x, v, rows); q_ = ["RGB".index(c) for c in R["order"]["best"]] if R["order"]["verdict"].startswith("EXCH") else [0, 1, 2]
    a2, R["frame_before"], R["frame_after"] = neighbours(at, Q, V[:, q_], -1 if d[k][1] < 0 else 1); v = V[a2[m]]; lead = at; at = a2; p = [("RGB".index(c)) for c in R["order"]["best"]]; w = v[:, p] if R["order"]["verdict"].startswith("EXCH") else v
    dif = np.abs(x - w).max(1); R["after"] = dict(likeness=round(float(np.mean([corr(x[:, c], w[:, c]) for c in range(3)])), 4), difference=round(float(np.abs(x - w).mean()), 2), far=round(float((dif > 24).mean()), 4), gain=[round(float(np.polyfit(w[:, c].astype(float), x[:, c].astype(float), 1)[0]), 3) for c in range(3)] if min(w.std(0)) > 1 else None, offset=[round(float(np.polyfit(w[:, c].astype(float), x[:, c].astype(float), 1)[1]), 1) for c in range(3)] if min(w.std(0)) > 1 else None)
    n = np.bincount(at[m], minlength=len(V)); st = np.ones(len(V)) if stands is None else stands; R["shown"] = round(float(st[n > 0].sum() / st.sum()), 5); R["missing"] = [[a, b] for a, b in spans(np.flatnonzero(n == 0)) if b - a >= 0]; miss = R["missing"]; R["missing_count"] = int((n == 0).sum()); R["missing_runs"] = len(miss); R["missing"] = sorted(sorted(miss, key=lambda z: z[0] - z[1])[:6])
    R["twice"] = int((n > 1).sum()); R["surplus"] = int((~m).sum()); R["blank"] = int((~o).sum())
    at = lead; first = np.array([a[0] if len(a := at[r][at[r] >= 0]) and at[r][0] >= 0 else -1 for r in range(len(at))]); g = np.diff(first)[(first[1:] >= 0) & (first[:-1] >= 0)]; vals, cnt = np.unique(g, return_counts=True); z = np.argsort(-cnt)[:5]
    R["row_step"] = dict(common=[[int(vals[i]), int(cnt[i])] for i in z], mean=round(float(g.mean()), 3) if len(g) else None); ins = np.diff(at, axis=1)[(at[:, 1:] >= 0) & (at[:, :-1] >= 0)]; R["slips_inside_rows"] = int((ins != 1).sum()); R["skipped_inside"] = int((ins[ins > 1] - 1).sum()); R["doubled_inside"] = int((1 - ins[ins < 1]).sum()); R["starts_at"], R["ends_at"] = (int(at[m].min()), int(at[m].max())) if m.any() else (None, None)
    R["pieces"] = dict(n=len(sc), middle=round(float(np.median([abs(q[2]) for q in sc])), 3) if sc else None, under_half=int(sum(abs(q[2]) < .5 for q in sc))); return R, at, k
def say(R):
    d, o, a = R["direction"], R["order"], R["after"]; t = o["table"]; b, s = o["best"], o["second"]
    print(f"\n== {R['name']}   {R['size'][0]} x {R['size'][1]} against {R['colours']} colours\n   direction: {d['best']}{', INVERTED' if d['inverted'] else ''} {d['score']}; next: {d['second']} {d['second_score']}   {'recognised' if R['recognised'] else 'NOT RECOGNISED'}")
    print(f"   colours: {o['verdict']}. Colour strength {o['colour']}. Best {b}: likeness {t[b][0]}, colour likeness {t[b][1]}, difference {t[b][2]}; next {s}: {t[s][0]}, {t[s][1]}, {t[s][2]}" + (f"; as it is: {t['RGB'][0]}, {t['RGB'][1]}, {t['RGB'][2]}; strips {o['strips'][0]} of {o['strips'][1]}" if b != "RGB" else ""))
    print(f"   after correction: likeness {a['likeness']}, difference {a['difference']}, pixels off by more than 24 levels {a['far']:.2%}, strength of each channel {a['gain']}, raised by {a['offset']}\n   pixels that show the frame before their own {R['frame_before']}, after {R['frame_after']} ({(R['frame_before'] + R['frame_after']) / R['size'][0] / R['size'][1]:.2%})")
    print(f"   shown {R['shown']:.3%} of the frames; missing {R['missing_count']} in {R['missing_runs']} runs, longest {R['missing']}; colours used twice {R['twice']}; pixels without a frame {R['surplus']} (see-through {R['blank']}; rows of one plain colour {R['blank_rows']}); video places {R['starts_at']} to {R['ends_at']}")
    print(f"   from one row to the next: {R['row_step']['common']} mean {R['row_step']['mean']}; slips inside rows {R['slips_inside_rows']} (skipped {R['skipped_inside']}, doubled {R['doubled_inside']}); pieces {R['pieces']}", flush=True)
