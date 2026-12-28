#!/bin/bash
# Downloads the lists of public models, one file at a time. usage: fetch.sh LIST.tsv OUTDIR LOG.tsv    LIST: collection<TAB>address.   Every file goes into its own new empty folder. Nothing is unpacked or run.
L=$1; O=$2; LOG=$3; n=0; tot=0; [ -e "$LOG" ] || printf 'collection\taddress\tbytes\tsha256\tfile\n' > "$LOG"
while IFS=$'\t' read -r c u; do
  grep -qF "	$u	" "$LOG" && continue
  d=$O/$c/$(printf %s "$u" | sha256sum | cut -c1-12); [ -e "$d" ] && continue; mkdir -p "$d"; f=$(basename "${u%%\?*}"); f=${f//%20/_}
  if curl -sfL --speed-limit 1000 --speed-time 20 --max-time 600 --max-filesize 420000000 -A "Mozilla/5.0" -o "$d/$f" "$u"; then b=$(stat -c %s "$d/$f"); tot=$((tot+b)); printf '%s\t%s\t%s\t%s\t%s\n' "$c" "$u" "$b" "$(sha256sum "$d/$f" | cut -d' ' -f1)" "$f" >> "$LOG"
  else printf '%s\t%s\tfailed %s\t\t\n' "$c" "$u" "$?" >> "$LOG"; fi
  [ $tot -gt 1300000000 ] && { echo "cap of 1,300 MB reached"; break; }; sleep 2
done < "$L"; echo "fetched $((tot/1000000)) MB"
