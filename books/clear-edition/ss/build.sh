#!/bin/bash
# ss/build.sh [passes]  -> out/ss1-ss3.pdf
cd "$(dirname "$0")/.."; mkdir -p out; n=ss1-ss3; python3 ss/chapter0.py; python3 review.py ss; python3 ss/keys.py
L(){ echo "\\renewcommand{\\lbfile}{review/ss/$(basename $1)}"; grep -qx "$1" ss/tight.txt && echo "\\tightlesson{$1}" || echo "\\lesson{$1}"; }
{ echo '\documentclass[11pt,twoside]{article}\usepackage{ss/ss}\begin{document}\input{ss/front/openers}\input{ss/front/front}\renewcommand{\lbfile}{none}'
for f in ss/topics0/*.tex; do echo "\\tightlesson{$f}"; done
for c in $(seq -w 1 13); do for f in ss/topics/$c-[0-8]*.tex ss/topics/$c-90.tex; do [ -f $f ] && L $f; done
  echo '\renewcommand{\lbfile}{none}'; [ -f review/ss/mix$c.tex ] && echo "\\tightlesson{review/ss/mix$c.tex}"; [ -f ss/topics/$c-99.tex ] && echo "\\lesson{ss/topics/$c-99.tex}"; done
[ -f ss/exams/papers.tex ] && echo '\input{ss/exams/papers}'
echo '\input{ss/front/keys}\printanswers\input{ss/front/end}\input{foundations/back/license}\end{document}'; } > out/$n.tex
for i in $(seq ${1:-3}); do pdflatex -interaction=nonstopmode -file-line-error -output-directory=out out/$n.tex > out/$n.txt; done
grep -E '^[^ ]+:[0-9]+:|^!|Undefined|not found' out/$n.txt | sort -u | head -30; grep -E 'Overfull .hbox \(([5-9]|[0-9]{2,})[.0-9]*pt' out/$n.txt | sort -u | head -40
pdfinfo out/$n.pdf | grep -E 'Pages|File size'
