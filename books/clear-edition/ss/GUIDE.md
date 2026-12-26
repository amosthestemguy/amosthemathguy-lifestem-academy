# SS 1 to SS 3 book: how to write a topic

One book for Nigerian senior secondary students. It prepares them for WAEC (WASSCE), NECO (SSCE) and JAMB (UTME). It opens with a short review of Primary 1 to JSS 3 (Chapter 0, made by script). Then 13 chapters, `contents.tsv`.

Amos: "definitions, key terms, and then example setup with the explanation of the example on the right, especially on the first 2 examples ... give more examples even ... as accessible as possible, without jargon, but with clarity, step-by-step explanations that allow them to see the patterns." And: "the simplicity is key."

Read first: `../GUIDE.md`, `../foundations/GUIDE.md`, `../ctc.sty`, `../foundations/foundations.sty`. Copy the look of `../foundations/topics/10-07.tex` and `../vol2/08-062.tex`. Their rules hold, with these differences.

## Each topic: `ss/topics/CC-TT.tex`
1. `\chap{C}{Title}` before the first topic of a chapter, then `\topic{C.T}{Title}` as in `contents.tsv`. Keep "(Add-On)".
2. `definitions`: 2 to 6 key terms. Look every term up, in this order: `bk/archimedes_glossary.txt`, `bk/archimedes_standards_full.txt`, `bk/euclid_definitions.txt`, `bk/euler_*.txt` (folder `/tmp/claude-0/s/974853094406/scratchpad/bk/`). Use the classic definition when it is clear to a 15-year-old: short quotation, exact words in ``...'', source in the third argument (`Archimedes Standards`; `Euclid, \emph{Elements}, Book I, Def.~15`; `Euler, \emph{Elements of Algebra}, Part I, Art.~198`). If the wording is hard add `\plain{}`. If no classic fits, give the standard definition and leave the source empty. Never quote from memory. The Archimedes Standards are copyrighted: one sentence per term, never whole passages.
3. `\key{}`: the one rule or formula, at most 3 short sentences.
4. **12 to 18 examples** in `\skill{}` groups, in a pattern, one change at a time. **The first two examples of every skill explain every step on the right.** After that, shorter notes. Every step on its own line. End each main skill with one example written like a WAEC, NECO or JAMB question (your own words and numbers).
5. Pictures (`\exfig`, tikz, pgfplots) wherever they teach: every graph, circle, triangle, bearing, solid, Venn diagram. To scale.
6. `\words{}` once if America or Britain says it another way (surd = radical, indices = exponents, gradient = slope, progression = sequence).
7. One `\world{Place, Country}{icon}{problem}{solution}` and one story: `\story{vol2/08-062}{Volume 2, entry 62}` only if the note fits and no other SS topic uses it, else `\storynote{}{}` with facts you are certain of.
8. `practice`: **16 to 20 problems**, easy to harder, with 2 or 3 marked `(WAEC style)`, `(NECO style)` or `(JAMB style)`.
About 4 to 5 pages. Spelling and words: British-Nigerian (factorise, centre, gradient, indices, metre), naira first (`\naira`).

Read the old lesson: `python3 /tmp/claude-0/s/974853094406/scratchpad/uni/ss.py 33` (`ss.py g 4` = chapter 4's Further Mathematics pages). Every skill in it must have an example here. The last column of `contents.tsv` names Volume 2 or 3 topics on the same skill: take over good, already checked examples and change words and numbers. Do not copy the old prose, and correct any mistake you find.

## At the end of each chapter
- `ss/topics/CC-90.tex`: `\topic{}{Going Further: Further Mathematics}` only if the old book has Going Further pages for the chapter: for each G topic a `\skill{}` with its definition or formula and 2 or 3 worked examples, then practice (2 or 3 problems each).
- `ss/topics/CC-99.tex`: `\topic{}{Exam Practice}`: `\begin{practice}` with 12 objective questions (`\pr{question \opts{a}{b}{c}{d}}{C}`) and then `\begin{practice}[1]` with 4 theory questions in parts, answers in short. Cover every topic of the chapter. Original questions only: never copy a real WAEC, NECO or JAMB question.

## Never
No promise about grades. No copied exam questions. No gambling or alcohol. No real child's name.
Tax, VAT and duty rates change: write "Use a VAT rate of 7.5%" (the rate is given in the problem).
Do not add mixed or spaced review: a script adds it.

## Checking (required)
- `ss/checks/CC-TT.py`: compute every example, world problem and practice answer from the problem itself (sympy, `assert`). Picture and proof items: re-solve by hand and list them in a comment.
- `foundations/one.sh ss/topics/CC-TT.tex` must print only the page count. Then look at `out/ss_CC-TT.png` and fix anything wrong, crowded, cut off or ugly.
- `python3 checks/quotes.py ss/topics/CC-TT.tex` must show 0 problems.
