curl -s https://index.commoncrawl.org/collinfo.json | jq -r '.[].id' | grep -E 'MAIN-201(5-(4|3)|6|7|8|9)' > ccs
while read c; do for u in 'unfavorablesemicircle.com/*' 'tomasf.se/projects/semi/*' 'twitter.com/unfavorablesemi*' 'www.youtube.com/channel/UClZgZSNNQkhncRVj6lmNpWw*' 'www.reddit.com/r/UnfavorableSemicircle/*'; do
curl -s -m 60 -G "https://index.commoncrawl.org/$c-index" --data-urlencode "url=$u" --data output=json --data limit=500 | grep '^{"urlkey' | sed "s/^/$c /" >> cc.out; sleep 2; done; done < ccs; echo done >> cc.out
