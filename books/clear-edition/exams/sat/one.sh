#!/bin/bash
# exams/sat/one.sh FILE.tex ...  builds SAT topics on their own -> out/s_NAME.pdf and pictures out/s_NAME-1.png ...
cd "$(dirname "$0")/../.."; n=s_$(basename "${1%.tex}")
{ echo '\documentclass[11pt,twoside]{article}\newcommand{\edition}{us}\usepackage{exams/exams}\begin{document}\input{exams/sat/sat.sty}\colorlet{orange}{c2}'; for f in "$@"; do echo "\\input{$f}"; done; echo '\printanswers\end{document}'; } > out/$n.tex
for i in 1 2; do pdflatex -interaction=nonstopmode -file-line-error -output-directory=out out/$n.tex > out/$n.txt; done
grep -E "^[^ ]+:[0-9]+:|Undefined|^!|not found" out/$n.txt | sort -u | head -20; grep -E "Overfull .hbox \(([5-9]|[0-9]{2,})[.0-9]*pt" out/$n.txt | sort -u | head; grep -E "Overfull .vbox \(([5-9]|[0-9]{2,})[.0-9]*pt" out/$n.txt
pdfinfo out/$n.pdf | grep Pages; rm -f out/$n-*.png; pdftoppm -r ${DPI:-60} -png out/$n.pdf out/$n; [ -n "$SHOW" ] && montage out/$n-*.png -tile ${COLS:-4}x -geometry +6+6 -background '#999' out/$n.png; rm -f out/$n-*.png
