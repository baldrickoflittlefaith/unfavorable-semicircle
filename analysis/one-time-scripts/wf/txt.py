import sys,re,html
t=open(sys.argv[1],errors='replace').read(); t=re.sub(r'(?s)<(script|style).*?</\1>','',t); print(re.sub(r'\s*\n\s*','\n',html.unescape(re.sub(r'<[^>]+>','\n',t))))
