#!/bin/bash
# foundations/build.sh us  -> out/ctc-volume-1.pdf      foundations/build.sh ng  -> out/primary1-jss3.pdf
# One text, two editions. Volume 1's own topics are read from vol1/, the new ones from foundations/topics/.
cd "$(dirname "$0")/.."; [ -n "$NOREVIEW" ] || python3 review.py us; L(){ case "$1" in review/*) lb=none;; *) lb=review/us/$(basename $1);; esac; echo "\\renewcommand{\\lbfile}{$lb}"; grep -qx "$1" foundations/tiny.txt && echo "\\tinylesson{$1}" || { grep -qx "$1" foundations/tight.txt && echo "\\tightlesson{$1}" || echo "\\lesson{$1}"; }; }; e=$1; [ "$e" = ng ] && n=primary1-jss3 || n=ctc-volume-1; mkdir -p out
{ echo '\documentclass[11pt,twoside]{article}\newcommand{\edition}{'$e'}\usepackage{foundations/foundations}\begin{document}\input{foundations/back/openers}\input{foundations/front}'
for c in $(seq -w 0 14); do
  for f in $( (ls vol1/$c-[0-8]*.tex; ls foundations/topics/$c-*.tex) 2>/dev/null | awk -F/ '{print $NF" "$0}' | sort | cut -d' ' -f2); do L $f; done
  [ -f vol1/$c-99.tex ] && L vol1/$c-99.tex; [ -f review/us/mix$c.tex ] && L review/us/mix$c.tex; L foundations/missions/$c.tex
done
echo "\\input{foundations/back/careers}\\input{foundations/back/warmups}\\input{foundations/back/reference}\\printanswers\\input{foundations/back/exam_$e}\\input{foundations/back/end}\\input{foundations/back/certificate}\\input{foundations/back/license}\\end{document}"; } > out/$n.tex
for i in $(seq ${2:-3}); do pdflatex -interaction=nonstopmode -file-line-error -output-directory=out out/$n.tex > out/$n.txt; done
grep -E '^[^ ]+:[0-9]+:|^!|Undefined|not found' out/$n.txt | sort -u | head -30; grep -E 'Overfull .hbox \(([5-9]|[0-9]{2,})[.0-9]*pt' out/$n.txt | sort -u | head -40
pdfinfo out/$n.pdf | grep -E 'Pages|File size'
