import re,sys,html,glob
for f in sorted(glob.glob(sys.argv[1]+'/*.html')):
  t=open(f,errors='replace').read();t=re.sub(r'(?s)<(script|style).*?</\1>','',t);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t)
  for m in re.finditer(sys.argv[2],t):print(f.split('/')[-1],'..',t[max(0,m.start()-150):m.end()+int(sys.argv[3])])
