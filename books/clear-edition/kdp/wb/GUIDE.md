# How to write a workbook chapter
The workbook goes beside the textbook. Each lesson is **one sheet: exactly 2 pages** with room to write. Every problem is NEW: never one from the textbook (the build tells you if it is).

Read first: `kdp/wb/api.py` (what you can write), the model lesson 01-07 in `kdp/wb/foundations/01.py`, `kdp/wb/wb.sty` (grids, number lines, writing lines, `\wbopts`). For each lesson read its textbook file, and use the same method, words and notation.
You write one file per chapter: `kdp/wb/SRC/NN.py`, first line `from api import *`. Edit nothing outside your own chapter files.

## Each lesson
- `T('key')`, then `R`: the method in one or two short lines.
- `F`: one half-finished example, 3 to 5 steps, 2 to 6 blanks (`\blk`), a short note beside each step.
- `P`: 10 problems (primary: 8), from the first kind in the lesson to the last, one small change at a time so the pattern shows. Give the instruction inside the problem unless it is an equation to solve that anybody would recognise; if all are the same kind, put the instruction in the first problem of each kind.
- `M`: one Find the Mistake. A real, common mistake, shown clearly. The answer says what went wrong and gives the correct answer.
- `W`: 1 or 2 real problems: science, technology, health, building, sport, trade, history of mathematics. History only when you are certain of the fact. Numbers must be realistic. No gambling, dice, cards or betting.
- `X`: exactly 3 short problems (under 80 characters, no pictures, instruction included). They appear in later lessons as Look Back, so each must make sense alone.
- Blank grids, number lines or figures to work on where the lesson is about graphs or shapes. Figures: TikZ in black and grey only, correct and to scale. The book prints in black ink: never refer to a colour.

## Rules
- Short sentences, simple words. No chatter. Never "simple", "easy", "just". Standard methods only (vertical algorithms; SADMEP for equations). American spelling (Nigerian books are converted by the build).
- `foundations` serves two editions: write `\ifng{Nigerian version}{American version}` for money, names of places or grades when they differ. `primary` and `ss`: Nigerian names, `\naira`. `vol2`, `vol3`: dollars, a mix of names from many countries.
- Never use they/he/she wrongly: use names or "the student".
- **Every answer gets a check** that Python computes from the problem's own numbers (sympy, fractions; `solve`, `expand(...)-expand(...)==0`, `near`). `9==9` or comparing your typed answer with itself is not a check. Use `'hand: why'` only for proofs, drawings and words; keep these few, and solve them twice.
- Python: raw strings `r'...'`; in f-strings double the braces. `x y z` are sympy symbols; `a_ b_ c_ n_ t_` too. `Q` is Fraction.
- Exact answers unless a rounded one is asked for. Units where needed. Money looks like `\$12.50`, `\naira 1,250`.

## Build and look
`python3 kdp/wb/build.py BOOK NN` for each chapter. Fix every line that says FIX (ignore "no sheet" for lessons you have not written yet). A sheet that takes 3 pages: change `split=`, use `cols=3` for short problems or cut words. Then look at the pages (`pdftoppm -r 50 -png out/wb-BOOK-NN.pdf /tmp/wb-BOOK-NN/p`, `montage -tile 6x`) and fix crowding, tiny work space, wrong figures and unclear questions. Page 1 and page 2 should both have good room; choose `split` for that. Look Back problems are added by the build.
Build one chapter at a time: other people share this computer (4 cores). Do not run git. Do not start helpers of your own.

Final report, under 150 words: chapters done, sheets, problems, how many checked by hand, anything a person should look at.
