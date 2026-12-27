#!/bin/bash
# ./build.sh vol1            builds the whole volume      -> out/vol1.pdf
# ./build.sh vol1/01-01.tex  builds one topic to look at  -> out/vol1_01-01.pdf (with its answers)
cd "$(dirname "$0")"; mkdir -p out
if [ -d "$1" ]; then n=$1; cat "$1/front.tex" > out/$n.tex; python3 review.py $n; pc=; for f in "$1"/[0-9]*.tex; do b=$(basename $f); c=${b:0:2}; [ -n "$pc" ] && [ "$c" != "$pc" ] && [ -f review/$n/mix$pc.tex ] && echo "\\input{review/$n/mix$pc.tex}" >> out/$n.tex; pc=$c; echo "\\input{$f}\\lookback{review/$n/$b}" >> out/$n.tex; done; [ -f review/$n/mix$pc.tex ] && echo "\\input{review/$n/mix$pc.tex}" >> out/$n.tex; echo '\printanswers\clearpage\renewcommand{\topicname}{References}\phantomsection\addcontentsline{toc}{section}{References}{\sffamily\bfseries\LARGE\color{navy}References\par}\vspace{3pt}{\color{navy}\hrule height 1.2pt}\vspace{10pt}\input{foundations/back/references}\end{document}' >> out/$n.tex
else n=$(basename "${1%.tex}"); n=$(dirname "$1" | tr / _)_$n; printf '\\documentclass[11pt,twoside]{article}\\usepackage{ctc}\\begin{document}\\input{%s}\\printanswers\\end{document}\n' "$1" > out/$n.tex; fi
for i in 1 2 $([ -d "$1" ] && echo 3); do pdflatex -interaction=nonstopmode -file-line-error -output-directory=out out/$n.tex > out/$n.txt; done
grep -E "^[^ ]+:[0-9]+:|Undefined|^!" out/$n.txt | sort -u | head -20
grep -E "Overfull .hbox \(([2-9][0-9]|[0-9]{3,})" out/$n.txt | sort -u | head -20
pdfinfo out/$n.pdf | grep Pages
