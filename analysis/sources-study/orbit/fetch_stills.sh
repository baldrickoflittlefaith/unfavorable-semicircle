# usage: fetch_stills.sh outdir     Commons searches for candidate stills and controls, one request at a time (not filtered by date; dates are in sources.tsv)
F="$(dirname "$0")/../fetch_commons.py"
while IFS='|' read a q; do nice python3 -I "$F" "$1/$a" "search:$q" 50 500; sleep 5; done <<X
s-lensflare|lens flare sun sky
s-balloon|high altitude balloon near space earth
s-iss-sun|sun International Space Station horizon
s-window|sun aircraft window sky
s-sunphone|sun sky overexposed phone
s-moonsun|sunset with moon sky
s-ctl-bridge|bridge river
s-ctl-dog|dog portrait
s-ctl-street|street market
s-ctl-flower|flower macro
X
