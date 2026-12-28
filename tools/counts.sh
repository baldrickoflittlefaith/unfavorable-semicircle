#!/bin/sh
# sh tools/counts.sh   from the project folder. Makes every counted table of the wiki again, in the order in which they build on one another, and lists what changed.
# Run it whenever a state, a kind of sound, a size or a number of tests has changed. Then correct the sentences that repeat a changed count.
set -e
for s in analysis/soundtracks-page/table.py analysis/compared-page/make.py analysis/compared-page/table.py analysis/second-channel-page/table.py; do echo "== $s"; python3 -B $s > /dev/null; done
python3 -B analysis/one-story/known.py > analysis/one-story/known.txt
python3 -B analysis/reconcile/count.py | head -1
git diff --stat -- analysis | cat
git diff -U0 -- analysis/soundtracks-page/counts.txt analysis/second-channel-page/counts.txt analysis/compared-page/count.txt analysis/one-story/known.txt | grep '^[-+][A-Za-z ]' | cut -c1-200
