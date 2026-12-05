#!/bin/bash
cd "$(dirname "$0")"
render(){ for c in "$@"; do npx --no-install hyperframes render -c compositions/$c.html --format webm -o ../out/$c.webm -f 30 -w 2 --quiet > ../out/$c.log 2>&1; echo "$c done $(date +%T)" >> ../out/progress.txt; done; }
render c1 c3 c5 c7 &
render c2 c4 c6 c8 &
wait
echo ALL_DONE >> ../out/progress.txt
