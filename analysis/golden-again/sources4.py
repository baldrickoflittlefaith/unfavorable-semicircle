"""sources4.py OUT : step 4. Places of public source names (the list of CHECKS.txt) in all values, against 300 shuffled orders of their own letters. Event numbers at the fixed place (+118) of records whose source is known. Only names of the list are printed."""
import sys, os, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import numpy as np; from head import find; from collections import Counter
OUT = sys.argv[1]; F = sorted(glob.glob(OUT+"/fit_*.npz")); VV = [np.nan_to_num(np.load(f)["v"], nan=300.) for f in F]; rng = np.random.default_rng(1); M = "Microsoft-Windows-"
BOTH = "AppReadiness|SettingSync|ParentalControls|AppXDeploymentServer|AppXDeployment-Server|AppModel-Runtime|Shell-Core|TWinUI|WindowsUpdateClient|Kernel-Power|GroupPolicy|TaskScheduler|Application-Experience|Diagnostics-Performance|DeviceSetupManager|NetworkProfile|Winlogon|DistributedCOM|Bits-Client|WMI-Activity|Security-SPP|User Profiles Service|CodeIntegrity|Kernel-PnP|UAC|LiveId|Immersive-Shell|PushNotifications-Platform|BackgroundTaskInfrastructure".split("|")
TEN = "Store|UniversalTelemetryClient|DeviceManagement-Enterprise-Diagnostics-Provider|Provisioning-Diagnostics-Provider|User Device Registration|SettingSync-Azure|SettingSync-OneDrive|ModernDeployment-Diagnostics-Provider|CloudStore|AppModel-State|StateRepository|HelloForBusiness|Windows-Defender-Exploit|Privacy-Auditing|Cortana".split("|")
u = lambda s: np.array([b for c in s for b in (ord(c), 0)], "f8")
def dist(v, p): n = len(p); c = np.cumsum(np.r_[0, v*v]); return np.sqrt(np.maximum(c[n:]-c[:-n]-2*np.correlate(v, p, "valid")+(p*p).sum(), 0)/n)
pre = u(M); W = []      # every place where "Microsoft-Windows-" stands: the 120 values after it
for v in VV:
    d = dist(v, pre)
    for k in np.flatnonzero(d < 4):
        if k == 0 or d[k] <= d[max(0, k-3):k+4].min():
            if k+len(pre)+110 < len(v): W.append(v[k+len(pre):k+len(pre)+110])
W = np.array(W); print("runs %d, values %d; places with %s: %d; the same with its letters shuffled: %s" % (len(F), sum(map(len, VV)), M, len(W), [sum((dist(v, u("".join(rng.permutation(list(M))))) < 4).sum() for v in VV) for _ in range(5)])); seen = np.zeros(len(W), bool)
for kind, names in (("8.1 and 10", BOTH), ("only 10", TEN)):
    for s in names:
        p = u(s); e = np.sqrt(((W[:, :len(p)]-p)**2).mean(1)); sh = min(np.sqrt(((W[:, :len(p)]-u("".join(rng.permutation(list(s)))))**2).mean(1)).min() for _ in range(300)); seen |= e < 2; print("  %-10s %-48s best %6.2f, shuffled %6.2f, places under 2: %d%s" % (kind, s, e.min(), sh, (e < 2).sum(), "  PASSES" if (e < 2).sum() >= 3 and sh > 3*e.min() else ""))
print("places with a name that is on neither list: %d of %d" % ((~seen).sum(), len(W)))
EV = {}
for v in VV:
    for k, _ in find(v):
        if k+400 > len(v): continue
        for nm, off, ch in (("AppReadiness/Operational", 259, u(M+"AppReadiness/Operational")), ("AppReadiness/Admin", 259, u(M+"AppReadiness/Admin")), ("SettingSync/Debug", 273, u(M+"SettingSync/Debug"))):
            if np.sqrt(((v[k+off:k+off+len(ch)]-ch)**2).mean()) < 2: EV.setdefault(nm, []).append((v[k+114], v[k+118], v[k+119], v[k+170])); break
        else: EV.setdefault("other", []).append((np.nan,)*4)
for nm, e in EV.items():
    e = np.array(e); print(nm, len(e), "records")
    if nm != "other": x = np.round(e[:, 1])+256*np.round(e[:, 2]); print("   event numbers:", Counter(x.astype(int)).most_common(14), "| level:", Counter(np.round(e[:, 0]).astype(int)).most_common(4), "| version of the event:", Counter(np.round(e[:, 3]).astype(int)).most_common(3))
