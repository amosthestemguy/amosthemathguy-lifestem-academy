#!/bin/bash
# ./nursery/build.sh          the whole booklet    -> out/nursery.pdf (cover, 14 lessons of 2 pages, answers)
# ./nursery/build.sh 02       one lesson to look at -> out/nursery_02.pdf
cd "$(dirname "$0")/.."; mkdir -p out; n=nursery${1:+_$1}
{ echo '\documentclass[12pt]{article}\newcommand{\edition}{ng}\usepackage{nursery/nursery}\begin{document}\setcounter{page}{1}'
  for f in nursery/topics/01-${1:-??}.tex; do echo "\\lesson{$f}"; done; echo '\printanswers\end{document}'; } > out/$n.tex
for i in 1 2; do pdflatex -interaction=nonstopmode -file-line-error -output-directory=out out/$n.tex > out/$n.txt; done
grep -E "^[^ ]+:[0-9]+:|Undefined|^!|Overfull|Missing character" out/$n.txt | sort | uniq -c | head -20
python3 - out/$n.txt <<'P'
import re,sys
t=re.sub(r'\n','',open(sys.argv[1],errors='replace').read());p=None
for f,n in re.findall(r'LASTPAGE (\S+\.tex) (\d+)',t):
    k=int(n)-(p if p is not None else (1 if '01-01' in f else 0));p=int(n)
    if k!=2:print(f,'has',k,'pages, not 2')
P
pdfinfo out/$n.pdf | grep Pages
