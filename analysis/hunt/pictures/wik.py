import re,sys,html
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'(?s)<(script|style).*?</\1>','',t);t=html.unescape(re.sub('<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
print('==',sys.argv[1],t[:int(sys.argv[2])])
