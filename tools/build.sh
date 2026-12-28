#!/bin/sh
# sh tools/build.sh: build the wiki, or wait for a build that began after this call and show its messages. One build serves all who asked before it began.
# Builds are numbered: build.started holds the number of the newest that began, build.done the number of the newest that ended.
cd "$(dirname "$0")/.." || exit 1
if ! command -v flock >/dev/null || ! command -v timeout >/dev/null; then exec nice python3 wiki/build.py; fi   # macOS has neither; build.py itself lets only one build run at a time
S=$PWD/work/build; mkdir -p "$S" || exit 1
number() { n=$(cat "$S/$1" 2>/dev/null); case $n in ''|*[!0-9]*) echo 0;; *) echo "$n";; esac; }
put() { echo "$2" >"$S/$1.tmp" && mv "$S/$1.tmp" "$S/$1"; }
before=$(number build.started)   # my changes are saved, so any build with a higher number has them
exec 9>"$S/build.lock"; flock 9
if [ "$(number build.done)" -le "$before" ]; then
  mine=$(($(number build.started) + 1)); put build.started $mine || exit 1
  timeout 400 nice python3 wiki/build.py >"$S/build.new" 2>&1; code=$?
  if [ $code -gt 1 ] || grep -q '^Traceback' "$S/build.new"; then echo "THE BUILD DID NOT FINISH (code $code): the site is as it was" >>"$S/build.new"; fi
  mv "$S/build.new" "$S/build.out"; put build.code $code && put build.done $mine || exit 1
fi
cat "$S/build.out"; exit "$(number build.code)"
