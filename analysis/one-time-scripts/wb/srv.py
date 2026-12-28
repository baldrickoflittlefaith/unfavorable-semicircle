from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import http.server,urllib.parse,pathlib
R=pathlib.Path(PROJECT);S=pathlib.Path(__file__).parent/'site'
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        p=urllib.parse.unquote(s.path.split('?')[0])
        for a,b in (('/wiki/file/',R),('/wiki/thumb/',S.parent/'r/wiki/_thumbs'),('/wiki/assets/',R/'wiki/assets')):
            if p.startswith(a): f=b/p[len(a):];break
        else: f=S/(p.removeprefix('/wiki/')+'.html')
        if not f.is_file(): s.send_error(404);return
        s.send_response(200)
        import mimetypes;s.send_header('Content-Type',mimetypes.guess_type(str(f))[0] or 'application/octet-stream');s.end_headers();s.wfile.write(f.read_bytes())
http.server.ThreadingHTTPServer(('127.0.0.1',18977),H).serve_forever()
