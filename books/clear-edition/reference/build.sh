#!/bin/bash
# reference/build.sh  -> out/reference-book.pdf   Every formula from Primary 1 or first grade to graduation, in one book.
cd "$(dirname "$0")/.."; mkdir -p out; python3 foundations/back/reference.py > foundations/back/reference.tex; sed 's/Tools for Mastering Mathematics: Reference/Numbers, Measures and First Formulas/;s/All the tables, rules and formulas in this book, in one place\. The number in brackets is the lesson that teaches it\./Primary 1 to JSS 3, or first grade to Algebra 1. The number in brackets is the lesson that teaches it in \\emph{Counting to Calculus, Volume 1}./' foundations/back/reference.tex > reference/first.tex; python3 reference/advanced.py > reference/advanced.tex; python3 reference/check.py || exit 1
for i in 1 2 3; do pdflatex -interaction=nonstopmode -file-line-error -jobname=reference-book -output-directory=out reference/book.tex > out/reference-book.txt; done
grep -E '^[^ ]+:[0-9]+:|^!|Undefined|not found' out/reference-book.txt | sort -u | head -20; grep -E 'Overfull .[hv]box \(([5-9]|[0-9]{2,})[.0-9]*pt' out/reference-book.txt | sort -u | head
pdfinfo out/reference-book.pdf | grep Pages
