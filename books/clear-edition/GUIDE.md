# How to write a topic (Clear Edition)

Goal, in Amos's words: "I don't want wordiness... Here's the key definitions, here's the key explanation, and then here's just examples back to back to back with a little bit on the side explaining each concept... No distraction... The examples should just be so clear that students can see the pattern and get it... We are not trying to hide anything from them."

**The gold standard is `vol1/01-01.tex`. Read it and `ctc.sty` first, and copy its look exactly.**

## Each topic file, in this order
1. `\chap{n}{Title}` only in the first topic of a chapter (Volume 3: `\chap[Precalculus]{n}{Title}` or `\chap[Geometry]{n}{Title}`), then `\topic{number}{Title}`. Same titles and numbers as the workbook.
2. `definitions` box: only the words this topic needs (1 to 5). `\defn{Term}{definition}{source}`, and `\plain{...}` when the historical wording is hard.
3. `\key{...}`: the one idea or method, at most 3 short sentences or a formula with its steps.
4. Examples: **at least 7 per topic.** If a topic has several skills, use `\skill{Name}` headings with at least 3 examples each (Volume 1 topics will usually have 12 to 20 examples). Order them so the pattern is visible: change one thing at a time, easy to harder.
   - Example 1 of a skill: every step on its own line, each with a short side note.
   - The others: the same steps, shorter notes. A side note is a few words, never a paragraph.
   - `\ex{problem}{math & note \\ math & note}`. The left column is already in display math (use `\text{}` for words); the right column is text.
   - `\exfig{problem}{steps}{tikz or pgfplots picture}` whenever a picture teaches it (all graphs, all geometry). Use `\begin{axis}[ctc,...]`. Pictures must be accurate and to scale.
5. `practice` (`\begin{practice}` = 2 columns, `[1]` or `[3]` if better): 12 to 16 problems of the same kinds as the examples, easy to harder. `\pr{problem}{answer}`; the answer prints at the back. Use pictures in problems when needed.
6. After the last topic of each chapter, a separate file `NN-999.tex` with `\topic{}{Word Problems}`: 3 examples and 8 to 10 problems covering the chapter. (Chapters of proofs or pure word-problem lessons: applications of the chapter instead.) Ordinary topics carry no word problems, unless the topic itself is about them (distance, mixtures, interest...).

Use the workbook's own problems where they fit (as examples, or as practice), and write new ones in the same style for the rest. Do not copy the old textbook's prose. It is the wordy version being replaced.

## Definitions: where they come from
- Prefer, in this order: **Archimedes Standards** glossary; **Euclid**; **Euler**. Otherwise give the standard modern definition and leave the source empty.
- Put quotation marks only around words copied exactly from the source files given to you. Never quote from memory. Never invent a source.
- Sources: `(Archimedes Standards)`, `(Euclid, \emph{Elements}, Book I, Def.~15)`, `(Euler, \emph{Elements of Algebra}, Part I, Art.~2)`.
- If a source definition is loose or incomplete by today's standard, use it and add the precise statement in `\plain{}`, or use the modern one. The student must never learn something false (for example: 1 is not prime).
- Name a person for a formula or theorem only when the attribution is standard and certain.

## Rules
- Standard methods only: vertical algorithms, number lines, PEMDAS, SADMEP (undo in reverse order) for equations. No Common Core strategies.
- Short sentences. Simple words. American spelling. No chatter, no history essays, no motivational lines, no "Notice that". Never say "simple", "easy" or "just".
- Exact values first; decimals only when asked. Simplify every answer. Use `\dfrac` where a fraction would look small.
- Units on every answer that has them.
- No page may have text running into the margin or notes overlapping.

## Checking (required)
- `checks/vol#_NN-NNN.py`: compute the answer of **every** example and practice problem from the problem itself (sympy, fractions, math; `assert`), not by comparing your own typed copies. Proofs and picture-reading problems: re-solve by hand and list them in a comment. Keep it compact.
- `./build.sh vol1/01-02.tex` must print only the page count (no errors, no overfull boxes). Then look at the pages: `pdftoppm -r 60 -png out/NAME.pdf out/NAME && montage ...` and view the picture. Fix anything ugly, cut off or wrong.

## Topic order for recording (Amos, 26 December 2026)
The Volume 1 / Primary 1 to JSS 3 book sets the list and order of topics. Record in that order, with one change: finish Chapter 1, then Chapter 0, then Chapter 2 onward. `tracker/build.py` makes the Mastery Tracker PDFs from the built book; the Lesson tracker site (`sites/tracker/`) has a Record next view in the same order.
