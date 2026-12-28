"""names.py DIR : is the name in the sound? The name is played through the joining filter and laid at every place of the undone sound."""
import sys, glob; from solve import kernel; from read2 import start, R, D; import numpy as np
CUT, W, per = .957, 60, 2
NAMES = ["Microsoft-Windows-AppReadiness", "Microsoft-Windows-AppLocker", "Microsoft-Windows-AppHost", "Microsoft-Windows-AppModel-Runtime", "Microsoft-Windows-AppXDeployment", "Microsoft-Windows-Application-Experience", "Microsoft-Windows-BitLocker-API", "Microsoft-Windows-CodeIntegrity", "Microsoft-Windows-Dhcp-Client", "Microsoft-Windows-DNS-Client", "Microsoft-Windows-GroupPolicy", "Microsoft-Windows-HelloForBusiness", "Microsoft-Windows-HomeGroup", "Microsoft-Windows-Kernel-Boot", "Microsoft-Windows-Kernel-Power", "Microsoft-Windows-Kernel-WHEA", "Microsoft-Windows-NetworkProfile", "Microsoft-Windows-PowerShell", "Microsoft-Windows-SettingSync", "Microsoft-Windows-Shell-Core", "Microsoft-Windows-SMBClient", "Microsoft-Windows-Store", "Microsoft-Windows-TaskScheduler", "Microsoft-Windows-WindowsUpdateClient", "Microsoft-Windows-WLAN-AutoConfig", "Microsoft-Windows-Winlogon", "Microsoft-Windows-WMI-Activity", "Microsoft-Windows-Wcmsvc", "Microsoft-Windows-UAC", "Microsoft-Windows-Ntfs", "Microsoft-Windows-Bits-Client", "Microsoft-Windows-Biometrics", "Microsoft-Windows-Diagnosis-DPS", "Microsoft-Windows-LiveId", "Microsoft-Windows-User Profile Service"]
def grid(y, p):
    N = int(len(y)/4410*R)-2; s = (np.arange(0, N, 1/per)+p)/R*4410; h = s.astype(int); q = s-h; return y[h]*(1-q)+y[h+1]*q
def lay(v, edge=12):
    """heights of the middle part, where the unknown neighbours matter little"""
    n = len(v); pos = np.arange(edge, n-edge, 1/per); return pos, kernel(pos[:, None]-np.arange(n)[None], CUT, W)@v
def places(z, v, edge=12):
    pos, m = lay(v, edge); L = len(m); a = m-m.mean(); aa = a@a; c1 = np.r_[0, np.cumsum(z)]; c2 = np.r_[0, np.cumsum(z*z)]; n = len(z)-L; S = c1[L:L+n]-c1[:n]; Q = c2[L:L+n]-c2[:n]-S*S/L; F = np.correlate(z, a, "valid")[:n]; g = np.clip(F/aa, .9, 1.1); b = np.clip(S/L-g*m.mean(), -1, 1)
    e2 = Q+g*g*aa-2*g*F+L*(S/L-g*m.mean()-b)**2; return np.sqrt(np.maximum(e2, 0)/L), g, b
u16 = lambda s: np.frombuffer(s.encode("utf-16le"), "u1").astype("f8")
if __name__ == "__main__":
    rng = np.random.default_rng(1); hits = []; T = u16(NAMES[0]); alt = {n: 99. for n in NAMES}; sh = [99.]*1000; mix = [u16("".join(rng.permutation(list(NAMES[0])))) for _ in range(1000)]; runs = sorted(glob.glob(D+"/src_*.npz"))
    for f in runs:
        y = np.load(f)["y"].astype("f8")
        if len(y)/4410*R < 900: continue
        p, _ = start(y); z = grid(y, p); e, g, b = places(z, T); k = np.flatnonzero(e < 3)
        last = -999
        for i in k[np.argsort(e[k])]:
            if all(abs(i-j) > 60 for j, *_ in [q for q in hits if q[4] == f[-9:-4]]): hits.append((i, e[i], g[i], b[i], f[-9:-4]))
        for n in NAMES: alt[n] = min(alt[n], places(z, u16(n))[0].min())
        if f in runs[:12]:
            for j in range(1000): sh[j] = min(sh[j], places(z, mix[j])[0].min()) if j < 1000//len(runs[:12])*(runs.index(f)+1) and j >= 1000//len(runs[:12])*runs.index(f) else sh[j]
    h = np.array([q[1:4] for q in hits]); print("places with the name under 3 bytes: %d, under 1.5: %d; misfit median %.2f, best %.2f; volume %.4f, shift %.2f" % (len(h), (h[:, 0] < 1.5).sum(), np.median(h[:, 0]), h[:, 0].min(), np.median(h[:, 1]), np.median(h[:, 2])))
    for n, q in sorted(alt.items(), key=lambda q: q[1])[:8]: print("  %-45s best misfit anywhere %.2f" % (n, q))
    q = np.array([v for v in sh if v < 99]); print("letters in random order: %d orders, each over one run; lowest misfit %.2f, median %.2f" % (len(q), q.min(), np.median(q)))
    f = "%s/src_%s.npz" % (D, hits[int(h[:, 0].argmin())][4]); y = np.load(f)["y"].astype("f8"); z = grid(y, start(y)[0]); print("every letter moved by d, same run:", "; ".join("%+d: %.2f" % (d, places(z, T+d*(np.arange(len(T)) % 2 == 0))[0].min()) for d in (-2, -1, 0, 1, 2)))
    np.save(D+"/hits.npy", np.array([(float(q[4]), q[0]/per, q[1], q[2], q[3]) for q in hits]))
