#!/bin/bash
# exams/act/view.sh 01-01 01-02 ... : builds these ACT topics alone and makes pictures in $OUT
cd "$(dirname "$0")/../.."; OUT=${OUT:-/tmp/actview}; mkdir -p $OUT; rm -f $OUT/v-*.png
{ echo '\documentclass[11pt,twoside]{article}\newcommand{\edition}{us}\usepackage{exams/exams}\begin{document}\colorlet{orange}{c1}\input{exams/act/act.sty}'; for f in "$@"; do echo "\\input{exams/act/$f}\\clearpage"; done; echo '\printanswers\end{document}'; } > $OUT/v.tex
for i in 1 2; do pdflatex -interaction=nonstopmode -file-line-error -output-directory=$OUT $OUT/v.tex > $OUT/v.txt; done
grep -aE "^[^ ]+:[0-9]+:|Undefined|^!|not found" $OUT/v.txt | sort -u | head -20; grep -aE "Overfull .hbox \(([5-9]|[0-9]{2,})[.0-9]*pt" $OUT/v.txt | sort -u | head -20
pdfinfo $OUT/v.pdf | grep Pages; pdftoppm -r ${R:-65} -png $OUT/v.pdf $OUT/v
