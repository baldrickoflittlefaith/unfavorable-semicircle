"""Counts the words of a wiki page outside folds, without and with captions. Usage: words.py PAGE.md"""
import re, sys
t = open(sys.argv[1]).read()
t = re.sub(r'\A---.*?\n---\n', '', t, flags=re.S)
t = re.sub(r'<details.*?</details>', '', t, flags=re.S)
def count(s):
    s = re.sub(r'\[\[([^]|]*)\|([^]]*)\]\]', r'\2', s)
    s = re.sub(r'\]\([^)]*\)', ']', s)
    s = re.sub(r'<[^>]*>', ' ', s)
    return len(re.findall(r"[^\s|*\-#>]*\w[^\s|]*", s))
body = re.sub(r'^::.*$', '', t, flags=re.M)
caps = ' '.join(m.split('|', 1)[1] for m in re.findall(r'^::.*$', t, flags=re.M) if '|' in m)
print('outside folds, without captions:', count(body), ' captions:', count(caps))
