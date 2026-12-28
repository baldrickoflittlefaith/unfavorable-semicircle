"""sentence.py DIR : one sentence of Windows' own error texts, against others and against its shuffled letters."""
import sys, glob, numpy as np
D = sys.argv[1]
T = ["This network connection does not exist.", "The system cannot find the file specified.", "The system cannot find the path specified.", "Access is denied.", "The handle is invalid.", "The parameter is incorrect.", "The operation completed successfully.", "Element not found.", "The network path was not found.", "The network name cannot be found.", "The device is not ready.", "The request is not supported.", "Not enough storage is available to process this command.", "The data is invalid.", "The process cannot access the file because it is being used by another process.", "The specified module could not be found.", "The service has not been started.", "The dependency service or group failed to start.", "Unspecified error", "The operation was canceled by the user.", "This operation returned because the timeout period expired.", "The semaphore timeout period has expired.", "The remote computer refused the network connection.", "The network location cannot be reached.", "The user name or password is incorrect.", "The specified network name is no longer available.", "The local device name is already in use.", "The network is not present or not started.", "Class not registered", "Catastrophic failure", "The pipe has been ended.", "Cannot create a file when that file already exists.", "The directory is not empty.", "No more data is available.", "The group or resource is not in the correct state to perform the requested operation.", "The object invoked has disconnected from its clients.", "Incorrect function.", "There is not enough space on the disk.", "The RPC server is unavailable.", "The operation identifier is not valid.", "Insufficient system resources exist to complete the requested service."]
rng = np.random.default_rng(1); V = [np.nan_to_num(np.load(f)["v"], nan=300.) for f in sorted(glob.glob(D+"/f_*.npz"))]
def score(s, X):
    t = np.array([ord(c) for c in s], "f8"); o = []
    for v in X:
        for par in (0, 1):
            u = v[par::2]; z = v[1-par::2]
            if len(u) <= len(t)+2: continue
            W = np.lib.stride_tricks.sliding_window_view(u, len(t)); d = W-t; d = d-np.clip(d.mean(1, keepdims=True), -4, 4); e = np.sqrt((d*d).mean(1)); o.append(e)
    return np.concatenate(o)
if __name__ == "__main__":
    for s in T:
        e = score(s, V); k = (e < 4).sum()
        if k or s == T[0]: print("%-60s best rms %.2f, places under 4: %d" % (s, e.min(), k))
        elif len(s) > 25 and e.min() < 9: print("   (nearest of the others: %s %.2f)" % (s, e.min()))
    X = [v for v in V if score(T[0], [v]).min() < 4]; m = [score("".join(rng.permutation(list(T[0]))), X).min() for _ in range(1000)]; print("the letters in 1,000 random orders, %d runs: lowest %.2f, median %.2f" % (len(X), min(m), np.median(m)))
