"""Which of the programs held here draws both lines in the frozen way? (M7) python -B analysis/tiny-typeface/programs.py FOLDER_WITH_TTF EMPTY_FOLDER"""
import subprocess, shutil, html; import sys; sys.path[:0] = ['analysis/tiny-typeface', 'analysis/golden-line']
from real import *
import java as jv
W = os.path.abspath(sys.argv[2]); VP = os.path.abspath(V); g, v, M = halves(); T = targets(M); T0, S = harvest(); TX = {4: CAP * 4, 5: S}; BASE = 40; X0 = 40
env = dict(os.environ, FONTCONFIG_FILE=W + '/fonts.conf', HOME=W, MOZ_HEADLESS='1'); open(W + '/fonts.conf', 'w').write('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig><dir>%s</dir><cachedir>%s/cache</cachedir></fontconfig>' % (os.path.dirname(VP), W))
def score(im, s):
    """im: grey levels, text anywhere. GOLDEN: any 51 columns of the drawn repeats; HARVEST: any place."""
    a = np.pad(im.astype(float), ((30, 30), (30, 60))) > LIMIT; o = outline(a).astype(float); ys = np.flatnonzero(a.any(1)); xs = np.flatnonzero(a.any(0)); b = -1.
    if not len(ys): return 0.
    for y in range(ys[0] - 6, ys[0] + 7):
        if s == 4:
            r = o[y:y + 9]
            for x in range(xs[0] + 46, xs[0] + 46 + 51): b = max(b, float((unit(r[:, x:x + 51]) * unit(M[2])).sum()))
        else:
            for x in range(max(0, xs[0] - 8), xs[0] + 9):
                c = o[y:y + 12, x:x + 322]
                if c.shape == (12, 322): b = max(b, float(unit(c).ravel() @ T0))
    return b
def rd(p): return np.asarray(Image.open(p).convert('L'))
def run(c, **k): subprocess.run(c, check=True, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120, **k)
def java(s, k): return jv.java([(VP, s, k, TX[s])])[0][0]
def magick(s, hint): run(['magick', '-size', '460x80', 'xc:black', '-fill', 'white', '-font', VP, '-pointsize', str(s), '-density', '72', '-define', 'type:hinting=' + hint, '-annotate', '+40+40', TX[s], W + '/m.png']); return rd(W + '/m.png')
CAIRO = '''import cairo,sys
s,hs,hm,t,o=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
f=cairo.ImageSurface(cairo.FORMAT_RGB24,460,80);c=cairo.Context(f);c.select_font_face("Verdana");c.set_font_size(s);q=cairo.FontOptions();q.set_antialias(cairo.ANTIALIAS_GRAY);q.set_hint_style(hs);q.set_hint_metrics(hm);c.set_font_options(q);c.set_source_rgb(1,1,1);c.move_to(40,40);c.show_text(t);f.write_to_png(o)'''
PANGO = '''import gi,cairo,sys
gi.require_version("Pango","1.0");gi.require_version("PangoCairo","1.0")
from gi.repository import Pango,PangoCairo
s,hs,rnd,t,o=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
f=cairo.ImageSurface(cairo.FORMAT_RGB24,460,80);c=cairo.Context(f);q=cairo.FontOptions();q.set_antialias(cairo.ANTIALIAS_GRAY);q.set_hint_style(hs);q.set_hint_metrics(cairo.HINT_METRICS_ON if rnd else cairo.HINT_METRICS_OFF)
l=PangoCairo.create_layout(c);x=l.get_context();PangoCairo.context_set_font_options(x,q);x.set_round_glyph_positions(bool(rnd));d=Pango.FontDescription("Verdana");d.set_absolute_size(s*Pango.SCALE);l.set_font_description(d);l.set_text(t,-1);c.set_source_rgb(1,1,1);c.move_to(40,30);PangoCairo.show_layout(c,l);f.write_to_png(o)'''
def ext(code, *a): run(['/usr/bin/python3', '-I', '-B', '-c', code, *map(str, a), W + '/c.png']); return rd(W + '/c.png')
def ffmpeg(s, fl): open(W + '/t.txt', 'w').write(TX[s]); run(['ffmpeg', '-y', '-f', 'lavfi', '-i', 'color=black:s=460x80', '-vf', "format=gray,drawtext=fontfile='%s':textfile='%s/t.txt':expansion=none:fontsize=%d:fontcolor=white:x=40:y=30:ft_load_flags=%s" % (VP, W, s, fl), '-frames:v', '1', W + '/f.png']); return rd(W + '/f.png')
def svg(s): return '<svg xmlns="http://www.w3.org/2000/svg" width="460" height="80"><rect width="460" height="80" fill="black"/><text x="40" y="40" font-family="Verdana" font-size="%dpx" fill="white">%s</text></svg>' % (s, html.escape(TX[s]))
def rsvg(s): open(W + '/r.svg', 'w').write(svg(s)); run(['rsvg-convert', W + '/r.svg', '-o', W + '/r.png']); return rd(W + '/r.png')
def firefox(s, geo): open(W + '/p.html', 'w').write('<!doctype html><meta charset=utf-8><style>@font-face{font-family:Vd;src:url("file://%s")}body{margin:0;background:#000;color:#fff;font:%dpx Vd;text-rendering:%s;white-space:nowrap}div{position:absolute;left:40px;top:30px}</style><div>%s</div>' % (VP, s, geo, html.escape(TX[s]))); os.makedirs(W + '/prof', exist_ok=True); open(W + '/prof/user.js', 'w').write('user_pref("security.fileuri.strict_origin_policy",false);user_pref("browser.shell.checkDefaultBrowser",false);user_pref("datareporting.policy.dataSubmissionEnabled",false);user_pref("toolkit.telemetry.enabled",false);user_pref("app.normandy.enabled",false);user_pref("app.update.enabled",false);'); run(['firefox', '--headless', '--no-remote', '--profile', W + '/prof', '--window-size=460,80', '--screenshot', W + '/x.png', 'file://' + W + '/p.html']); return rd(W + '/x.png')
def gs(s): open(W + '/g.ps', 'w', encoding='latin-1', errors='replace').write('0 setgray 0 0 460 80 rectfill 1 setgray /Verdana findfont %d scalefont setfont 40 40 moveto (%s) show showpage' % (s, TX[s].replace('–', '-'))); run(['gs', '-q', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pnggray', '-dTextAlphaBits=4', '-g460x80', '-r72', '-sFONTPATH=' + os.path.dirname(VP), '-sOutputFile=' + W + '/g.png', W + '/g.ps']); return rd(W + '/g.png')
def pillow(s, lay):
    im = Image.new('L', (460, 80)); ImageDraw.Draw(im).text((40, 30), TX[s], 255, ImageFont.truetype(VP, s, layout_engine=lay)); return np.asarray(im)
def office(s):
    open(W + '/o.svg', 'w').write(svg(s)); run(['soffice', '-env:UserInstallation=file://' + W + '/lo', '--headless', '--convert-to', 'png', '--outdir', W + '/lo-out', W + '/o.svg']); return rd(W + '/lo-out/o.png')
WAYS = [('Java 2D, smoothed', lambda s: java(s, 1)), ('Java 2D, not smoothed', lambda s: java(s, 0)), ('ImageMagick, fitting off', lambda s: magick(s, 'none')), ('ImageMagick, as supplied', lambda s: magick(s, 'normal'))]
WAYS += [('cairo, fitting %s, widths %s' % (a, b), lambda s, i=i, j=j: ext(CAIRO, s, i, j, TX[s])) for i, a in ((1, 'off'), (4, 'full')) for j, b in ((1, 'exact'), (2, 'whole pixels'))]
WAYS += [('Pango, fitting off, widths %s' % b, lambda s, j=j: ext(PANGO, s, 1, j, TX[s])) for j, b in ((0, 'exact'), (1, 'whole pixels'))]
WAYS += [('FFmpeg drawtext, as supplied', lambda s: ffmpeg(s, 'default')), ('FFmpeg drawtext, fitting off', lambda s: ffmpeg(s, 'no_hinting')), ('librsvg', rsvg), ('Firefox', lambda s: firefox(s, 'auto')), ('Firefox, geometricPrecision', lambda s: firefox(s, 'geometricPrecision')), ('Ghostscript, a hyphen for the dash', gs), ('Pillow, basic layout', lambda s: pillow(s, ImageFont.Layout.BASIC)), ('Pillow, Raqm layout', lambda s: pillow(s, ImageFont.Layout.RAQM)), ('LibreOffice', office)]
print('the frozen drawing itself, through this measure:', ['%.3f' % score(line(TX[s], V, s, 40)[0], s) for s in (4, 5)])
for n, f in WAYS:
    r = []
    for s in (4, 5):
        try: r.append('%.3f' % score(f(s), s))
        except Exception as e: r.append('not run (%s)' % type(e).__name__)
    print('%-42s GOLDEN %s | HARVEST %s' % (n, *r), '| mark met' if all(x[0] in '01' for x in r) and float(r[0]) >= .901 and float(r[1]) >= .917 else '', flush=True)
q = rd(W + '/lo-out/o.png'); print('LibreOffice\'s picture:', q.shape, 'brightest', q.max())
im = [ext(CAIRO, s, h, 2, TX[s]) for s in (4, 5, 9, 12) if s in TX or not TX.update({s: CAP}) for h in (1, 4)]; print('cairo, places that change when fitting is switched on, at 4, 5, 9, 12 pixels:', [int((im[i] != im[i + 1]).sum()) for i in (0, 2, 4, 6)])
