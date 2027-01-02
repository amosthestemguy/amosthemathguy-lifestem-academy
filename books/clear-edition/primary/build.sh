#!/bin/bash
# primary/build.sh [passes]  -> out/primary1-6.pdf
cd "$(dirname "$0")/.."; mkdir -p out; n=primary1-6; python3 review.py primary; python3 primary/spell.py
L(){ echo "\\renewcommand{\\lbfile}{primary/gen/r/$(basename $1)}"; grep -qx "$1" primary/tight.txt && echo "\\tightlesson{$1}" || echo "\\lesson{$1}"; }
{ echo '\documentclass[12pt,twoside]{article}\newcommand{\edition}{ng}\usepackage{primary/primary}\begin{document}\input{primary/front/openers}\input{primary/front/front}'
for c in $(seq -w 1 15); do for f in primary/gen/$c-*.tex; do [ -f $f ] && L $f; done
  echo '\renewcommand{\lbfile}{none}'; [ -f primary/gen/r/mix$c.tex ] && echo "\\tightlesson{primary/gen/r/mix$c.tex}"; done
[ -f primary/exams/papers.tex ] && echo '\input{primary/gen/papers}'
echo '\input{primary/front/tables}\printanswers\input{primary/front/end}\input{foundations/back/license}\end{document}'; } > out/$n.tex
for i in $(seq ${1:-3}); do pdflatex -interaction=nonstopmode -file-line-error -output-directory=out out/$n.tex > out/$n.txt; done
grep -E '^[^ ]+:[0-9]+:|^!|Undefined|not found' out/$n.txt | sort -u | head -30; grep -E 'Overfull .hbox \(([5-9]|[0-9]{2,})[.0-9]*pt' out/$n.txt | sort -u | head -40
pdfinfo out/$n.pdf | grep -E 'Pages|File size'
