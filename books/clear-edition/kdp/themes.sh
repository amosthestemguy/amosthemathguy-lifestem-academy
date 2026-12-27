#!/bin/bash
# bash kdp/themes.sh   every theme book after bash themes/all.sh: KDP interior, cover and check, four at a time
cd "$(dirname "$0")/.."
python3 -c "import sys;sys.path.insert(0,'themes');from series import T;print('\n'.join(T))" | xargs -P 4 -I{} sh -c 'PASSES=2 python3 kdp/interior.py theme-{} && python3 kdp/cover.py theme-{} && python3 kdp/check.py theme-{}'
