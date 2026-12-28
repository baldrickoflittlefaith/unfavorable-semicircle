"""Reads the keyword fields of saved YouTube pages and writes pages.tsv.

  python3 -I pages.py FOLDER [FOLDER ...]     from the project folder; the folders hold the saved pages

Three places: <meta name="keywords">, <meta property="og:video:tag"> and "keywords" in the player's data.
"standard" = YouTube's own words, in the language of the page, which it writes on a channel's page when nobody typed any.
"empty"    = the field is there with nothing in it, as on a video's page without tags.
"gone"     = the page only says that the video or the account no longer exists, so it tells nothing about tags.
"""
import glob
import html
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STANDARD = ('video, sharing, camera phone', 'vidéo, partage, téléphone', 'video, delen, cameratelefoon')
# saved pages of videos that no longer say whose they are: known from the lists of videos
GONE = {'G4GJmw3NnpA': 'first channel', 'ft1ECF1zhTI': 'first channel', 'hQL3FqvERmU': 'first channel',
        'CZhfDh5QtAM': 'second channel'}
FIRST, SECOND = 'UClZgZSNNQkhncRVj6lmNpWw', 'UCLEBJyqL1KKsKKz_aBqfPaQ'



def address(name):
    stamp, rest = name[:14], name[15:].rsplit('.', 1)[0]
    m = re.match(r'www\.youtube\.com_channel_(UC[\w-]{22})_?(.*)', rest)
    if not m:
        return f'web.archive.org/web/{stamp}/https://www.youtube.com/watch?v={rest}'
    tail = re.sub(r'_?(spf|app)_', r'?\1=', m[2])
    return f'web.archive.org/web/{stamp}/https://www.youtube.com/channel/{m[1]}' + ('/' + tail if tail and tail[0] != '?' else tail)


out = []
for folder in sys.argv[1:]:
    for p in sorted(glob.glob(os.path.join(folder, '*'))):
        name = os.path.basename(p)
        if not re.match(r'\d{14}_', name):
            continue
        s = open(p, encoding='utf8', errors='replace').read()
        s = s.replace('\\"', '"').replace('\\u003c', '<').replace('\\u003e', '>').replace('\\u0026', '&')
        meta = [html.unescape(x) for x in re.findall(r'<meta name="keywords" content="(.*?)">', s)]
        og = [html.unescape(x) for x in re.findall(r'<meta property="og:video:tag" content="(.*?)">', s)]
        js = sorted(set(re.findall(r'"keywords": ?"([^"]*)"', s)))
        kind = ('first channel' if FIRST in name else 'second channel' if SECOND in name else 'video page')
        if kind == 'video page':
            who = re.search(r'itemprop="channelId" content="([\w-]+)"', s)
            who = who[1] if who else ''
            kind += {FIRST: ', first channel', SECOND: ', second channel'}.get(who) or ', ' + GONE.get(name[15:].rsplit('.', 1)[0], 'control')
        said = ('no field' if not meta else 'standard' if meta[0].startswith(STANDARD) else 'typed' if meta[0]
                else 'empty' if js == [''] else 'gone')
        d = name[:14]
        out.append((f'{d[:4]}-{d[4:6]}-{d[6:8]}', kind, address(name), said,
                    ' | '.join(meta), ' | '.join(og), ' | '.join(js)))
out.sort()
with open(os.path.join(HERE, 'pages.tsv'), 'w') as f:
    f.write('date\tkind\taddress\tkeywords\tmeta_keywords\tog_video_tag\tplayer_keywords\n')
    f.writelines('\t'.join(r) + '\n' for r in out)
count = {}
for r in out:
    count.setdefault((r[1], r[3], '' if 'control' in r[1] else r[4]), []).append(r[0])
for k, v in sorted(count.items()):
    print(len(v), v[0], v[-1], *k, sep='\t')
