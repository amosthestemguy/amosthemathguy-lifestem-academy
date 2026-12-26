#!/bin/bash
# exams/physics/look.sh 01-02 01-03 ... -> out/ph_look.png : the pages of these topics, side by side
cd "$(dirname "$0")/../.."; rm -f out/phl_*.png; for a in "$@"; do pdftoppm -l $(( $(pdfinfo out/ph_$a.pdf | awk "/Pages/{print \$2}") - 1 )) -r ${R:-58} -png out/ph_$a.pdf out/phl_$a; done
montage out/phl_*.png -trim +repage -tile ${N:-5}x -geometry +8+8 -background '#999' out/ph_look.png; rm -f out/phl_*.png
