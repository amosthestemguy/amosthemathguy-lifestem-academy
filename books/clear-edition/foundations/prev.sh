#!/bin/bash
# foundations/prev.sh NAME file.tex ...  -> out/NAME.pdf (quick look at back pages)
cd "$(dirname "$0")/.."; n=$1; shift; { echo '\documentclass[11pt,twoside]{article}\usepackage{foundations/foundations}\begin{document}'; for f in "$@"; do echo "\\input{$f}"; done; echo '\end{document}'; } > out/$n.tex
for i in 1 2; do pdflatex -interaction=nonstopmode -file-line-error -output-directory=out out/$n.tex > out/$n.txt; done; grep -E '^[^ ]+:[0-9]+:|^!' out/$n.txt | sort -u | head; grep -E 'Overfull .hbox \(([5-9]|[0-9]{2,})' out/$n.txt | sort -u | head; pdfinfo out/$n.pdf | grep Pages
