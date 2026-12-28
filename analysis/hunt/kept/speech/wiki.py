import re,html,sys
for n in sys.argv[2:]:
    t=open(sys.argv[1]+"/"+n+".html",errors='replace').read()
    t=re.sub(r'(?s)<(script|style).*?</\1>','',t);t=re.sub(r'<[^>]+>',' ',t);t=html.unescape(t);t=re.sub(r'\s+',' ',t)
    i=t.find("Contents"); print("####",n,len(t)); print(t[600:4100])
