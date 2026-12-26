#!/bin/bash
# primary/build.sh [passes]  -> out/primary1-6.pdf
cd "$(dirname "$0")/.."; mkdir -p out; n=primary1-6; python3 review.py primary
L(){ echo "\\renewcommand{\\lbfile}{review/primary/$(basename $1)}"; grep -qx "$1" primary/tight.txt && echo "\\tightlesson{$1}" || echo "\\lesson{$1}"; }
{ echo '\documentclass[12pt,twoside]{article}\newcommand{\edition}{ng}\usepackage{primary/primary}\begin{document}\input{primary/front/openers}\input{primary/front/front}'
for c in $(seq -w 1 15); do for f in primary/topics/$c-*.tex; do [ -f $f ] && L $f; done
  echo '\renewcommand{\lbfile}{none}'; [ -f review/primary/mix$c.tex ] && echo "\\tightlesson{review/primary/mix$c.tex}"; done
[ -f primary/exams/papers.tex ] && echo '\input{primary/exams/papers}'
echo '\input{primary/front/tables}\printanswers\input{primary/front/end}\input{foundations/back/license}\end{document}'; } > out/$n.tex
for i in $(seq ${1:-3}); do pdflatex -interaction=nonstopmode -file-line-error -output-directory=out out/$n.tex > out/$n.txt; done
grep -E '^[^ ]+:[0-9]+:|^!|Undefined|not found' out/$n.txt | sort -u | head -30; grep -E 'Overfull .hbox \(([5-9]|[0-9]{2,})[.0-9]*pt' out/$n.txt | sort -u | head -40
pdfinfo out/$n.pdf | grep -E 'Pages|File size'
