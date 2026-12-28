import re,html,sys
for p in sys.argv[1:]:
    s=open(f"wk/{p}.html",errors="replace").read(); s=re.sub(r"(?s)<(script|style).*?</\1>","",s)
    if "Page not found" in s: print("###",p,"404"); continue
    s=re.sub(r"<h[1-4][^>]*>(.*?)</h[1-4]>",lambda m:"\n@@"+re.sub("<[^>]+>","",m[1])+"\n",s,flags=re.S)
    t=html.unescape(re.sub(r"<[^>]+>"," ",s)); t=re.sub(r"[ \t\r]+"," ",t)
    parts=re.split(r"\n@@",t); full=p in("Audio_composites","Handshake","Unknown_Voice")
    print("###",p)
    for q in parts:
        q=re.sub(r"\s+"," ",q)
        if full or re.match(r"[^ ]*\s*(\w+ ){0,3}(audio|sound)",q,re.I): print("  -",q[:2600 if full else 900])
        elif not full:
            for x in re.split(r"(?<=[.!?]) ",q):
                if re.search(r"audio|sound|voice|spectro|SSTV|morse|frequency",x,re.I): print("    .",x[:260])
