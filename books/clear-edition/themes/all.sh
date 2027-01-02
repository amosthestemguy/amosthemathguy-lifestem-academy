#!/bin/bash
# bash themes/all.sh [passes] : every theme book, four at a time -> out/theme-*.pdf   (bash themes/all.sh tight : first find the lessons to set tighter)
cd "$(dirname "$0")/.."
python3 -c "import sys;sys.path.insert(0,'themes');from series import T;print('\n'.join(T))" | xargs -P 4 -I{} python3 themes/build.py {} ${1:-3}
