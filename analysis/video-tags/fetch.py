"""One polite request at a time to a public web archive. Every request is written to requests.tsv.

  python3 -I fetch.py cdx OUTDIR LIST       LIST: one video id per line; asks for captures of 2015 to 2017
  python3 -I fetch.py get OUTDIR ADDRESS NAME

Gap of 4 seconds; 5 minutes of rest after a 429 or 503; stops for good after the third; 300 requests at most.
"""
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, 'requests.tsv')
GAP, LIMIT = 4, 300


def rows():
    return [l.rstrip('\n').split('\t') for l in open(LOG)][1:] if os.path.exists(LOG) else []


def ask(address):
    old = rows()
    if len(old) >= LIMIT:
        sys.exit('limit of requests reached')
    if sum(r[1] in ('429', '503') for r in old) >= 3:
        sys.exit('refused three times: stopped')
    if not os.path.exists(LOG):
        open(LOG, 'w').write('time_utc\tstatus\tbytes\taddress\n')
    req = urllib.request.Request(address, headers={'User-Agent': 'curl/8.17.0'})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            status, body = r.status, r.read()
    except urllib.error.HTTPError as e:
        status, body = e.code, b''
    except Exception as e:                      # no answer: time out or connection refused
        status, body = type(e).__name__, b''
    with open(LOG, 'a') as f:
        f.write(f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\t{status}\t{len(body)}\t{address}\n")
    time.sleep(300 if status in (429, 503) else GAP)
    return status, body


def main():
    mode, out = sys.argv[1:3]
    os.makedirs(out, exist_ok=True)
    if mode == 'get':
        status, body = ask(sys.argv[3])
        print(status, len(body))
        if body:
            open(os.path.join(out, sys.argv[4]), 'wb').write(body)
        return
    for i in open(sys.argv[3]).read().split():
        p = os.path.join(out, i + '.cdx')
        if os.path.exists(p):
            continue
        q = urllib.parse.urlencode({'url': 'https://www.youtube.com/watch?v=' + i, 'from': '2015', 'to': '2017',
                                    'fl': 'timestamp,original,statuscode,mimetype,length', 'limit': '20'})
        status, body = ask('https://web.archive.org/cdx/search/cdx?' + q)
        if status == 200:
            open(p, 'wb').write(body)
            if body.strip():
                print(i, body.decode('utf8', 'replace').strip(), flush=True)


main()
