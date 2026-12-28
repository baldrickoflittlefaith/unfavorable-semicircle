"""The pictures of STEP 3 and the known one: name -> grey, usable places."""
from lib import *
def load():
    here = os.getcwd(); os.chdir(ROOT); sys.path.insert(0, ROOT + "/analysis/undither"); import panels
    P = panels.everything(); os.chdir(here); g = lambda n: (P[n]["raw"].astype(np.float32).mean(2), P[n]["y"] >= 0)
    H = P["HARVEST bottom"]; b = H["raw"].astype(np.float32).mean(2)[:, :631], np.ones((296, 631), bool)
    out = {"BRING": bring(), "GOLDEN bottom right": g("bottom right"), "GOLDEN top left": g("top left"), "HARVEST top left, first": g("HARVEST top left, first"), "HARVEST top left, second": g("HARVEST top left, second"), "JALVINSACH": g("JALVINSACH, rows moved back"), "HARVEST bottom": b}
    k = (np.arange(147 * 147) % 2 == 0).reshape(147, 147)
    for i, c in enumerate((20, 242, 464)): out["HARVEST bottom, cut %d" % (i + 1)] = b[0][75:222, c:c + 147], k      # BRING's size, every second pixel lost
    return out
if __name__ == "__main__":
    for n, (a, m) in load().items(): print(n, a.shape, "usable %.2f" % m.mean(), "mean %.0f, spread %.0f" % (a[m].mean(), a[m].std()))
