#!/bin/bash
# foundations/one.sh foundations/topics/01-10.tex ...   builds those files on their own -> out/f_NAME.pdf and a picture out/f_NAME.png (ss_NAME or primary_NAME for those books)
cd "$(dirname "$0")/.."; d=$(echo "$1" | cut -d/ -f1); case "$d" in ss|primary) p=${d}_;; *) p=f_;; esac; n=$p$(basename "${1%.tex}"); { echo '\documentclass['$([ "$d" = primary ] && echo 12 || echo 11)'pt,twoside]{article}\usepackage{'$([ "$d" = primary ] && echo primary/primary || echo foundations/foundations)'}\begin{document}\colorlet{orange}{c1}'; for f in "$@"; do echo "\\input{$f}"; done; echo '\printanswers\end{document}'; } > out/$n.tex
for i in 1 2; do pdflatex -interaction=nonstopmode -file-line-error -output-directory=out out/$n.tex > out/$n.txt; done
grep -E "^[^ ]+:[0-9]+:|Undefined|^!|not found" out/$n.txt | sort -u | head -20; grep -E "Overfull .hbox \(([5-9]|[0-9]{2,})[.0-9]*pt" out/$n.txt | sort -u | head
pdfinfo out/$n.pdf | grep Pages; rm -f out/$n-*.png; pdftoppm -r 60 -png out/$n.pdf out/$n && montage out/$n-*.png -tile 4x -geometry +6+6 -background '#999' out/$n.png && rm -f out/$n-*.png
