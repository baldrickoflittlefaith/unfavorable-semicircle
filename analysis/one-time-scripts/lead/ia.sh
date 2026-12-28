cd "$1/ia"
q(){ echo "Q $1: $(curl -s -m 50 -G https://archive.org/advancedsearch.php --data-urlencode "q=$1" -d 'fl[]=identifier&fl[]=title&rows=40&output=json' | jq -c '[.response.numFound, [.response.docs[]|.identifier+" | "+(.title|tostring)]]')"; }
q 'unfavorablesemicircle' & q '"unfavorable semicircle" OR "unfavourable semicircle"' & q 'ufsc AND (semicircle OR sagittarius OR transcription)' & q '"stabilitory newing"' & q 'unfavorablesemi' & wait
c(){ echo "CDX $1"; curl -s -m 55 "https://web.archive.org/cdx/search/cdx?url=$1&filter=statuscode:200&collapse=urlkey&fl=timestamp,original,mimetype,length&limit=$2"; echo; }
c 'tomasf.se/projects/semi/*' 400 > tomasf.txt & c 'docs.google.com/spreadsheets/d/1FllOeyy1GVwHB6AXcAHcHV5RTWfzRmc9wmlYG0BEa5E*' 20 > cab.txt &
curl -s -m 50 https://archive.org/metadata/wiki-ufsc.fandom.com-20261213 | jq -r '.files[]|[.name,.size]|@tsv' > w1.txt & curl -s -m 50 https://archive.org/metadata/wiki-ufscfandomcom | jq -r '.files[]|[.name,.size]|@tsv' > w2.txt & 
c 'unfavorablesemicircle.com/*' 3000 > ufsc.txt & wait
cat cab.txt; wc -l tomasf.txt ufsc.txt; grep -vE '\.(png|jpe?g|gif|mp4)' tomasf.txt | cut -c1-170 | head -60
echo; grep -iE 'transcri|\.csv|\.txt|\.xls|\.ods|spreadsheet' ufsc.txt | cut -c1-200 | head -40; cat w1.txt; echo; cat w2.txt
