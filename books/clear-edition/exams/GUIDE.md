# AP and CLEP books: how to write one

Amos: students "should be able to get a perfect score on the CLEP exams and AP exams using the massive amount of practice problems"; the books follow "the same type of order" as Volumes 1 to 3: "definitions, key terms, and then example setup with the explanation of the example on the right, especially on the first 2 examples ... accessible, without jargon, but with clarity, step-by-step explanations that allow them to see the patterns". "The simplicity is key."

Read first: `../GUIDE.md`, `../ctc.sty`, `../foundations/foundations.sty`, `OUTLINES.md` (official exam facts: cover everything in the outline, nothing outside it). Copy the look of `../vol3/02-016.tex` and `../ss/topics/05-05.tex`.

## Files
- **New topic:** `exams/POOL/CC-TT.tex` with `\topic{C.T}{Title}` (no `\chap`). A topic can be used by several books (AP and CLEP), so do not name one exam in the body. Mark what only one exam needs with a separate topic.
- **Book:** `exams/books/BOOK/`: `book.json` {brand,title,sub,icons[6]}; `contents.tsv` (`#<TAB>Chapter title`, then a path per line, optionally `<TAB>new title`; numbering is automatic; at most 15 chapters; `CC-99.tex` = Exam Practice, no number); `openers.tex` (`\opener{n}{3 icons}{big question}{place fact}{who uses this}` for each chapter, see `../ss/front/openers.tex`); `exam.tex` (`\fronthead{The Exam at a Glance}`: a table of sections, questions, minutes, calculator; a table of chapter, share of the exam, days to spend); `tests.tex` (2 full practice tests); `formulas.tex` (`\backpart{Formulas and Facts}`, short).
- **Build:** `python3 exams/build.py BOOK 2` makes the look-back boxes, mixed reviews, contents, answers. It must print only the page count. Under 590 pages.
- **One file:** `foundations/one.sh exams/POOL/CC-TT.tex`.

## Each topic (3 to 5 pages)
1. `definitions`: 2 to 6 key terms, one sentence each. Maths: use the classics when clear (see `../ss/GUIDE.md` point 2 for the lookup files). Science: quote a classic only if you have its real text open; otherwise a plain standard definition with an empty source.
2. `\key{}`: the one idea or formula, at most 3 short sentences.
3. **10 to 14 examples** in `\skill{}` groups, one change at a time. **The first two of every skill explain every step on the right.** Then shorter notes. In sciences many examples are ideas, not sums: the left side is the reasoning in short steps, the right side says why. Include reading a graph, a table, and an experiment (variables, control, conclusion). End each main skill with one written like the exam (your own words and numbers).
4. Pictures to scale wherever they teach: graphs, cells, circuits, apparatus, forces, energy diagrams (tikz/pgfplots, simple and labelled).
5. One `\world`, and one `\storynote{}{}` with history you are certain of (dates "about" if unsure).
6. `practice`: **20 to 24 problems**, easy to exam level, at least 8 as 4-choice questions with `\opts`. Wrong choices come from real mistakes students make.
Plain words. Short sentences. Explain each technical word the first time. No idioms.

## Exam Practice, end of each chapter (`CC-99.tex`)
20 multiple-choice questions (4 choices for AP; 5 choices for the CLEP mathematics books and 4 or 5 for the others, as their FACTS files say) and 2 written questions in parts with a short scoring list in the answer.

## Practice tests (`tests.tex`)
Same number of questions, sections, minutes, shares and calculator rules as the real exam. `\startexam{t1}`, `\q{topic number}{question \opts{}{}{}{}}{answer}`, `\showanswers{t1}`. Answers name the topic and give a short reason when it is not obvious. Written questions: a scoring list.

## Never
Copy or lightly change a real AP, CLEP or textbook question. Promise a score. Use the College Board's own sentences. Gambling or alcohol. A real child's name. Write model or tool names. State a fact you are not sure of: leave it out.
**Origins and evolution:** teach what the exam tests, clearly and correctly, because the student must answer it. Write "ancient" or "long ago" instead of giving ages in millions of years, unless the exam needs the number; then say it as what the exam expects.

## Checking (required)
`exams/checks/POOL_CC-TT.py`: compute every number and every maths answer (sympy or plain Python, `assert`); list in a comment the idea answers you re-solved by hand. Exactly one choice is right in every multiple-choice question. Spread the right letters evenly. Look at the picture of every page and fix what is crowded or cut off. No git. One build at a time: other helpers share this machine.
