# Primary 1 to Primary 6 book: how to write a topic

For one child of about 9, anywhere in the world, used in Primary 6 in Nigeria. It covers all elementary mathematics taught in Nigeria, Singapore, Hong Kong, Taiwan, India and the UK, prepares for the Common Entrance, and leads into *Primary 1 to JSS 3* / *Counting to Calculus, Volume 1*.

Amos: "a concrete, pictorial, abstract version ... we have the picture, trying to bring it to life ... even more to life, assuming 9-year-olds", "definitions, key terms, then example setup with the explanation of the example on the right, especially on the first 2 examples ... then give more examples", "accessible ... without jargon, step by step ... I want them to get the patterns". And "the simplicity is key".

**The model is `primary/topics/03-01.tex`. Look at its built pages first and copy it exactly.** Read `primary/primary.sty` for the picture helpers (counters, groups, arrays, place value blocks, fraction bars and pies, bar models, number lines with jumps, clock, place value chart), then `../GUIDE.md`, `../foundations/GUIDE.md`, `../ctc.sty`, `../foundations/foundations.sty`; their rules hold.

## Each topic: `primary/topics/CC-TT.tex`
1. `\chap{C}{Title}` before the first topic of a chapter; then `\topic{C.T}{Title}` as in `contents.tsv`.
2. `\cpa{touch it}{picture}{write it}`: something to do with things found at home or school (at most 30 words), the same thing drawn, the same thing in numbers. All three show the SAME example.
3. `definitions`: 1 to 4 words. Use the classic definition when a 9-year-old can follow it with help: sources and rules as in `ss/GUIDE.md` item 2 (Archimedes Standards, Euclid, Euler; exact words in ``...'', one sentence; never from memory). Give the plain words FIRST or in `\plain{}`. If no classic is clear, write your own plain definition, source empty.
4. `\key{}`: one rule, at most 2 short sentences.
5. **10 to 14 examples** in `\skill{}` groups, small steps, one change at a time. The first two examples of each skill explain every step on the right. **At least 6 examples have a picture that shows the mathematics** (`\exfig`). Start with pictures, end with numbers only. Include a bar model wherever a word problem suits one.
6. `\sayit{}`: one sentence to say aloud. `\words{}` once if another country uses another word (HCF = GCF, BODMAS = PEMDAS, carrying = regrouping...).
7. One `\world{Place, Country}{icon}{problem}{solution}`: animals, sport, space, food, boats, trains, helping people. Vary the countries. Add `\storynote{}{}` only when a short true story fits (about one topic in three).
8. `\helper{}`: one or two sentences for a parent or teacher: what to do, what to ask, or the usual mistake and its fix.
9. `practice`: 12 to 16 problems, 2 to 4 with pictures, easy to harder, the last one or two in the style of a Common Entrance question (your own words and numbers).
3 to 4 pages (12 pt type). Sentences of at most 12 words where you can. No jargon. American spelling, as in the model; metric units; naira, dollars, pounds, rupees and others.
Colours in pictures: `sky`, `sun`, `leaf`, `rose`, `navy` (not `orange`: it changes with the chapter).

Read the old lessons in the last column of `contents.tsv`: `python3 /tmp/claude-0/s/974853094406/scratchpad/uni/lesson.py 15 41`. Every skill there needs an example here. `foundations/topics/` and `vol1/` teach most of the same skills to older children: take ideas and checked numbers from them, change the problems, and make it slower and more pictorial. Standard methods only: carrying, borrowing, long multiplication, long division, SADMEP for equations.

## Never
No promises about grades or exams. No gambling, alcohol or weapons. No real child's name. No copied exam questions. Never "easy", "simple" or "just".
Do not add mixed or spaced review: a script adds it.

## Checking (required)
- `primary/checks/CC-TT.py`: compute every example, world problem and practice answer from the problem itself with `assert`. Picture items: count or measure from the macro's own numbers and list them in a comment.
- `foundations/one.sh primary/topics/CC-TT.tex` must print only the page count. Then LOOK at `out/primary_CC-TT.png`: pictures must match the words, nothing crowded, cut off or touching.
- `python3 checks/quotes.py primary/topics/CC-TT.tex` must show 0 problems.
