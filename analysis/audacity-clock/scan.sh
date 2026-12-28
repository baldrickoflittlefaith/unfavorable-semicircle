#!/bin/bash
# Lists every srand and rand in unpacked source trees, read as text. Usage: bash scan.sh DIR   (DIR/<version>/t = one tree)
cd "$1" || exit 1
I=(--include='*.c' --include='*.cpp' --include='*.cc' --include='*.cxx' --include='*.h' --include='*.hpp' --include='*.inl')
for d in */t; do
  echo "## ${d%/t}"
  (cd "$d"; grep -rnE '\b(s?rand|srandom|random_shuffle|_holdrand)\b *\(' "${I[@]}" . | grep -vE '/ffts/|/tests?/|/test_[a-z_]*/|/examples?/|/samples/|/demos/|/pm_test/|test_file_io|/libflac/src/flac/|/tiff/tools/' | sed 's/^\.\///;s/[[:space:]]\+/ /g' | sort | cut -c1-150)
done
