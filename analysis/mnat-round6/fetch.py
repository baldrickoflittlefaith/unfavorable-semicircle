"""fetch.py LIST.json FOLDER : file lists of public repositories (no file contents), each in its own new folder. Anonymous; nothing is executed. LIST: names of repositories. Writes FOLDER/_lists/trees.jsonl"""
import sys, json, os, subprocess, hashlib
from concurrent.futures import ThreadPoolExecutor
L = json.load(open(sys.argv[1])); R = sys.argv[2]; env = {"PATH": os.environ["PATH"], "HOME": "/nonexistent", "GIT_TERMINAL_PROMPT": "0", "GIT_CONFIG_NOSYSTEM": "1", "GIT_HTTP_USER_AGENT": "generic-client", "GIT_LFS_SKIP_SMUDGE": "1"}; out = f"{R}/_lists/trees.jsonl"
done = {json.loads(l)["repo"] for l in open(out)} if os.path.exists(out) else set()
def one(n):
    d = f"{R}/{hashlib.sha1(n.encode()).hexdigest()[:12]}"
    if n in done or os.path.exists(d): return None
    try:
        subprocess.run(["git", "clone", "-q", "--bare", "--depth", "1", "--filter=blob:none", f"https://github.com/{n}.git", d], env=env, timeout=120, check=True, capture_output=True)
        c = subprocess.run(["git", "--git-dir", d, "log", "-1", "--format=%H %cs"], env=env, capture_output=True, text=True).stdout.split(); t = subprocess.run(["git", "--git-dir", d, "ls-tree", "-r", "-z", "HEAD"], env=env, capture_output=True).stdout.decode("utf8", "replace").split("\0")
        return dict(repo=n, dir=d, commit=c[0], date=c[1], files=[(x.split("\t")[0].split()[2], x.split("\t")[1]) for x in t if x.lower().endswith((".uasset", ".uproject"))])
    except Exception as e: return dict(repo=n, dir=d, error=type(e).__name__, files=[])
with ThreadPoolExecutor(2) as ex, open(out, "a") as o:
    for r in ex.map(one, L):
        if r: o.write(json.dumps(r) + "\n"); o.flush()
