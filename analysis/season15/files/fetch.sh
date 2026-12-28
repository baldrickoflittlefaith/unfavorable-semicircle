#!/bin/sh
# Fetch the genuine Unreal files again: first 90,001 bytes of each address in genuine-files.tsv, one at a time, into folder $1, named by git blob.
# The addresses follow each project's newest version, so check the hash in the list. Never open them with anything but the scripts here.
tail -n +2 genuine-files.tsv | while IFS="$(printf '\t')" read -r blob size url hash; do [ -s "$1/$blob" ] || { curl -s --max-time 40 -r 0-90000 -o "$1/$blob" "$url"; sleep 1; }; done
