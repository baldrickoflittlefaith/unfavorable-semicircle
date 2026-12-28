"""Compare mnat's list of source files with the original files listed in our viewer manifest, by file size and SHA-256 prefix."""
import json,re,urllib.parse
R='sources/mnat-github/repo/manifests/archive.json'
ours=json.load(open('viewer/web/manifest.json'))['videos']
bysize={}
for v in ours: bysize.setdefault(v['size'],[]).append(v)
hashes={re.search(r'\?v=([0-9a-f]+)',u).group(1):v['title'] for v in ours for u in v['src'].values() if u and '?v=' in u}
for e in json.load(open(R))['entries']:
    name=urllib.parse.unquote(e['url']).split('/')[-1]
    h=next((t for k,t in hashes.items() if e['sha256'].startswith(k)),None)
    s=[v['title'] for v in bysize.get(e['bytes'],[])]
    print('SAME-HASH' if h else 'same-size' if s else 'OTHER',e['id'],e['bytes'],name,sep='\t')
