"The Google+ post of 14 March 2016 and the tweet of 19 March: to which character set do the replaced signs belong? Run from the project folder."
import re,html
import os,sys;os.path.exists("sources/web-finds/reddit-wayback/4ae3kh.md") or sys.exit("The Reddit thread 4ae3kh is missing. To fetch it: python3 tools/get_threads.py 4ae3kh")
post=open("sources/web-finds/reddit-wayback/4ae3kh.md").read()
a=[l for l in post.split("\n") if re.search(r"itemprop|http|<|>|class=|div|span",l) or any(ord(c)>160 for c in l)]
h=html.unescape(open("sources/web-finds/twitter-wayback/20160622013702_unfavorablesemi_status_711024340754669568.html",encoding="utf-8",errors="replace").read())
m=re.search(r'class="TweetTextSize[^"]*tweet-text"[^>]*>(.*?)</p>',h,re.S) or re.search(r'og:description" content="(.*?)">',h,re.S)
tw=html.unescape(re.sub("<[^>]+>","",m.group(1)));print("tweet:",len(tw),"signs")
def split(t,skip):
    s=sorted({c for c in t if ord(c)>126 and c not in skip});ok=[];no=[]
    for c in s:
        d=chr(ord(c)-3)
        try:d.encode("cp1252");ok.append((c,d))
        except UnicodeEncodeError:no.append((c,hex(ord(c))))
    return ok,no
for n,t,k in (("post","\n".join(a),"·•”“"),("tweet",tw,"“”")):
    ok,no=split(t,k);far=[x for x in ok if ord(x[0])>255]
    print(n,"kinds of replaced signs beyond the keyboard: %d; three places lower in Windows-1252: %d; not: %s"%(len(ok)+len(no),len(ok),no))
    print("   of those outside the first 256 places of the table:",[(c,d) for c,d in far])
P={d for c,d in split("\n".join(a),"·•")[0]};T={d for c,d in split(tw,"")[0]}
print("tweet's signs also in the post: %d of %d; the post has %d of the 123 signs of Windows-1252 above 127"%(len(P&T),len(T),len(P)))
n=sum(ord(c)>126 and c not in "·•”“" for c in tw);print("tweet: %d replaced signs beyond the keyboard among %d, 1 in %.0f"%(n,len(tw),len(tw)/max(n,1)))
