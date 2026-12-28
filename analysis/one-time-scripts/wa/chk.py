from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,re,glob,os,json,pathlib,threading,http.server,urllib.parse
sys.path.insert(0,PROJECT + '/wiki'); sys.dont_write_bytecode=True
import build as b
W=pathlib.Path('/tmp/work/wa')
out={}
_w=b.publish
def write(url,body): out[url]=body
b.write=write
b.SITE=W/'site'; b.shutil.rmtree(b.SITE,ignore_errors=True); b.SITE.mkdir()
def pub(url,path,mime=None):
    b.routes.setdefault(url,dict(path=str(path),mime=mime or b.mimetypes.guess_type(str(path))[0] or 'application/octet-stream')); return b.quote(url)
b.publish=pub
b.manifest=json.loads((b.ROOT/'viewer/web/manifest.json').read_text())
b.videos={f'{v["coll"]}/{v["slug"]}':v for v in b.manifest["videos"]}
b.pixels={k:v["pixels"] for k,v in b.videos.items() if v.get("pixels")}|{s["coll"]:s["pixels"] for s in b.manifest["series"]}
b.ours=b.ids(); b.links=json.loads((b.HERE/"links.json").read_text()) if (b.HERE/"links.json").exists() else {}
b.pages=b.load(); b.cited={}
for p in b.pages.values(): b.render(p)
ids={u[6:]:set(re.findall(r'id="([^"]+)"',h)) for u,h in out.items()}
mine={p['slug'] for p in b.pages.values() if p['folder'] in('first-channel','second-channel','ideas')}-{'original-series'}
for n in sorted(mine):
    h=out['/wiki/'+n]; a=h[h.find('<article>'):h.find('</article>')]
    t=re.sub(r'<[^>]+>',' ',a)
    for bad in ('::','[[',']]','](','**','(R:','(Y:','<a '):
        if bad in t: i=t.find(bad); print(n,bad,repr(t[max(0,i-60):i+60]))
    for m in re.finditer(r'href="/wiki/([\w-]+)#([\w-]+)"',a):
        if m[2] not in ids.get(m[1],()): print(n,'anchor',m[0])
    for m in re.findall(r'alt="([^"]*)"',a):
        if '&lt;' in m or '](' in m: print(n,'alt',m[:80])
    if '<p><figure' in a: print(n,'p-figure')
    if 'href=""' in a or 'href="()' in a: print(n,'empty href')
print(len(mine),'checked')
if len(sys.argv)>1:
    vr={r['url']:r for r in json.loads((b.ROOT/'viewer/routes.json').read_text())}
    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(s):
            u=urllib.parse.unquote(s.path.split('?')[0])
            if u in out: d=out[u].encode(); m='text/html; charset=utf-8'
            elif u in b.routes: r=b.routes[u]; d=(b.ROOT/r['path']).read_bytes() if not r['path'].startswith('/') else open(r['path'],'rb').read(); m=r['mime']
            elif s.path.split('?')[0].startswith('/c/'):
                f=b.ROOT/'viewer/composites'/u[3:]
                if not f.exists(): s.send_error(404); return
                d=f.read_bytes(); m='application/octet-stream'
            else: s.send_error(404); return
            s.send_response(200); s.send_header('Content-Type',m); s.send_header('Content-Length',str(len(d))); s.end_headers(); s.wfile.write(d)
        def log_message(s,*a): pass
    pass
