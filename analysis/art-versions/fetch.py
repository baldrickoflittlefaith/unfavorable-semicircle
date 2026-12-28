"""The public history of the English article 'Art', 2014 to the posting day of HARVEST. One request every 20 seconds, at most 150 (one a second was refused after 18).
Raw replies go to the folder given; no editor names or comments are asked for.
python -I -B analysis/art-versions/fetch.py list|halve|rest RAWDIR"""
import sys, json, time, urllib.request, urllib.parse, os, re, glob
RAW = sys.argv[2]; API = 'https://en.wikipedia.org/w/api.php?'
def ask(**q):
    n = len(glob.glob(RAW + '/reply-*.json'))
    if n >= 150: sys.exit('150 requests reached')
    q = dict(q, action='query', format='json', formatversion='2', maxlag='5')
    time.sleep(20)
    req = urllib.request.Request(API + urllib.parse.urlencode(q), headers={'User-Agent': 'research-script/1.0'})
    try: d = urllib.request.urlopen(req, timeout=60).read()
    except urllib.error.HTTPError as e: sys.exit('refused: %s %s' % (e.code, e.read()[:300]))
    open(RAW + '/reply-%03d.json' % n, 'wb').write(d); d = json.loads(d)
    if 'error' in d: sys.exit('error: ' + str(d['error'])[:300])
    return d
LIST, TEXT = RAW + '/list.json', RAW + '/text.json'
def get(ids):
    """lead sections of up to 50 revisions"""
    have = json.load(open(TEXT)) if os.path.exists(TEXT) else {}
    ids = [i for i in ids if str(i) not in have]
    for k in range(0, len(ids), 50):
        d = ask(prop='revisions', revids='|'.join(map(str, ids[k:k + 50])), rvprop='ids|content', rvslots='main', rvsection='0')
        for p in d['query'].get('pages', []):
            for r in p.get('revisions', []): have[str(r['revid'])] = r['slots']['main'].get('content')
        if 'warnings' in d: print('warning', str(d['warnings'])[:300])
        json.dump(have, open(TEXT, 'w'))
    return have
def first(t):
    """the opening sentence as wikitext: from the bold Art to the end of its paragraph"""
    if t is None: return None
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    m = re.search(r"^[^\n{|\[]*'''\W*art.*$", t, re.M | re.I)
    return m.group(0).strip() if m else '(no opening found) ' + t[:200]
if __name__ == '__main__':
    if sys.argv[1] == 'list':
        out = []; more = {}
        old = ask(prop='revisions', titles='Art', rvprop='ids|timestamp|sha1|size', rvlimit='1', rvstart='2013-12-31T23:59:59Z', rvdir='older')
        out += old['query']['pages'][0]['revisions']
        while True:
            d = ask(prop='revisions', titles='Art', rvprop='ids|timestamp|sha1|size', rvlimit='500', rvstart='2014-01-01T00:00:00Z', rvend='2016-10-10T23:59:59Z', rvdir='newer', **more)
            out += d['query']['pages'][0]['revisions']
            if 'continue' not in d: break
            more = {k: v for k, v in d['continue'].items() if k != 'continue'}
        json.dump(out, open(LIST, 'w')); print(len(out), 'revisions,', len({r.get('sha1') for r in out}), 'different texts', out[0]['timestamp'], out[-1]['timestamp'])
    else:
        L = json.load(open(LIST)); ids = [r['revid'] for r in L]
        if sys.argv[1] == 'halve':
            f = lambda i: first(get([ids[i]])[str(ids[i])])
            def halve(a, b):
                if b - a < 2 or f(a) == f(b): return
                m = (a + b) // 2; f(m); halve(a, m); halve(m, b)
            f(0); f(len(ids) - 1); halve(0, len(ids) - 1)
        else:
            seen = {}; [seen.setdefault(r.get('sha1') or r['revid'], r['revid']) for r in L]
            get(list(seen.values()))
        print('texts held', len(json.load(open(TEXT))), '| requests', len(glob.glob(RAW + '/reply-*.json')))
