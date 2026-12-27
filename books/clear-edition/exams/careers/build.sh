#!/bin/bash
# Builds the career book. Usage: bash exams/careers/build.sh   ->  out/career-prep.pdf
# Order: exams/books/career-prep/front.tex, exams/careers/CC-TT.tex, answers, sources, license.
cd "$(dirname "$0")/../.." || exit 1; mkdir -p out; J=out/career-prep.tex
{ echo '\documentclass[12pt,twoside]{article}\usepackage{exams/careers/careers}\begin{document}\input{exams/books/career-prep/front}'
  for f in exams/careers/[01][0-9]-[0-9][0-9].tex; do echo "\\input{${f%.tex}}"; done
  echo '\printanswers\input{exams/books/career-prep/sources}\input{foundations/back/license}\end{document}'; } > $J
for i in 1 2 3 4; do pdflatex -interaction=nonstopmode -file-line-error -output-directory=out $J > out/career-prep.txt; done
echo "errors:";   grep -aE '^[^ ]+:[0-9]+:|^!|undefined|multiply defined' out/career-prep.txt | sort -u | head
echo "overfull:"; grep -aE 'Overfull' out/career-prep.txt | sort -u | head
pdfinfo out/career-prep.pdf | grep Pages
