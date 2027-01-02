# How to write one term of daily lessons

One term is one file, `days/<course>-<term>.txt`: 8 weeks of 5 days. Days are numbered by the week of the year: term 1 is 1.1 to 8.5, term 2 is 9.1 to 16.5, term 3 is 17.1 to 24.5, term 4 is 25.1 to 32.5, term 5 is 33.1 to 40.5. The topic of each week is fixed in `academy.js`. Read a finished term first (`pfin-2.txt`, `ent-2.txt`) and match it.

## The reader and the voice
Students aged 14 to 18 in the United States and Nigeria, many still learning English. Short, plain sentences. Active verbs. Say it once and stop. Spell the American way. Define a hard word the first time (line W). Warm and respectful, never childish. No hype, no filler, no em dashes, and no "not X but Y" lines written for effect. About 11,500 to 13,000 words for a term.

God made the world and people are made for a purpose. Bring this in where it truly belongs, not in every paragraph. Quote the King James Version, in straight double quotes, with the reference.

Our method is deliberate practice: break an idea into small steps, show worked examples, practice from easy to hard, and bring old ideas back. Pair every problem with something the student or family can do about it.

## The week
1. Learn the idea: B, 3 to 5 L, W, 2 Q, D.
2. "A true story: ...": a real person or event from history or the Bible, told in 4 to 6 short L blocks, the last one the lesson. Then W, 2 Q, D, C.
3. "Solve it: ...": L for the rules, 1 to 3 X, then 8 P from easy to hard. At least one P in naira with a Nigerian name.
4. "Do it: ...": 4 to 5 D steps in real life, then Q.
5. "Report and quiz: week N": B, T, and 10 Z. The tenth begins "Review:" and goes back to an earlier week or term.

Week 8 of a term is different: Day 1 reviews the whole term, Day 2 is a story, Day 3 has 10 mixed P, Day 4 is the term project, and Day 5 is the term test.

## The lines
`== week.day Title` starts a day. Then one letter, a space and the text. ` | ` separates parts.
- `B` opening. `L heading | text`. `W word = meaning`. `Q question | answer`. `D` something to do. `N` a note for parents and teachers. `T` writing task. `C source name | https link`.
- `X problem | step | step | answer` (the last part is the answer).
- `G title | heading ; heading ; heading | cell ; cell ; cell | ...` is a table. Every row has the same number of cells. If the last row starts with "Total", its columns are added up and checked. Four columns at most, because phones are narrow. A blank cell is one space or a dash.
- `P problem | answer | working | python sum` such as `P ... | $405 | 310 + 95 = 405 | 310+95`. The answer is ONE number, with $, ₦, £ in front or % after if needed, and no other words. If you round, say so in the problem and use round() in the sum. The working ends with no full stop.
- `Z question | right | wrong | wrong | wrong | why`. The right answer is always first in the file (the page mixes them). Make the wrong answers believable. Some must be the result of a common mistake. Do not let the right answer always be the longest.

Write sums with the real signs × ÷ + − and spaces, as in `45 ÷ 1.80 = 25`. The script works them out again, so a rounded result needs enough decimals to be right, or the word "about" in place of the equals sign.

## Quotations and facts
- Straight double quotes "..." are only for exact words found in the source books; the script looks them up. Everything else, including example speech, uses curly quotes “...”.
- Check every date, name and number in a story against a real page before you write it, and link that page on line C (open it and see that it works). If sources differ, say “about” or leave it out. Never invent a quotation, a person, a study or a figure.
- Laws, rates and limits change. Give the year beside any figure (“in 2027”) and send the student to the official page.
- One story, one place. Do not use a story that another term has used.

## Rules
- No gambling, dice, playing cards or coin tosses.
- Ask a parent first when a task needs money, travel, an account or meeting people. Never ask a student to give out private information.
- Teach; do not give personal tax, legal or investment advice, and never promise a result, a score, a job or a profit.
- Do not copy AP, CLEP or textbook questions. Write your own.
- No politics of the day. Be fair to every group of people.

## Check it
`python3 lessons.py <key> <folder of source books as .txt>` must end with "0 problems". Then read the whole file once more as a student would. Ask of every quiz question: is exactly one answer right?

# Middle school (grades 5 to 8) and the other subjects

Everything above still holds, with these changes. Grade 7 students are 12 or 13. Use shorter days (about 280 to 320 words of teaching, 10,500 to 12,500 words for a term, not counting passages) and explain every new idea with a thing they can see or touch. Speak to the student. When a grade 7 task uses heat, tools, chemicals, the internet, money or a trip, a parent or teacher is with the student, and the step says so.

## More lines
- `E title | paragraph | paragraph` is a passage from a real book, shown in a reading box. It must match the source book word for word; ` . . . ` marks a cut. 80 to 400 words. A day with E needs a line C with the link to the book. For a poem, make each stanza one part and put ` / ` between its lines: `E Sonnet 18 | first line / second line / third line`. Put the hard words of the passage on W lines.
- `F question | answer | why` is typed practice with words. Accept every fair answer: `who / whom he saw`. Capital letters, commas and full stops do not count when it is marked, so do not test them this way. The answer is 1 to 4 words, and the question must make it plain what to type. `why` ends with no full stop. Use F or P on one day, not both.
- For a term that reads one book: the first lines are `# text: name | Title of the book` and `# part 1 Act 1, Scene 1: the duke` for each part. The text itself is `name.js`, made by a small script `name.py` from the Project Gutenberg file: `TEXTS.name={"1":[[0,"prose","Speaker"],[1,"verse line\nverse line","Speaker"]],"2":...};` (first number 1 for verse, 0 for prose; the speaker may be left out). Then `R 3-4` gives the parts to read that day, and `S 3` a shorter choice. About 600 to 2,200 words a day.

## The week in each subject
- **Science:** 1 learn the idea; 2 worked examples and the true story of who found it; 3 do the experiment (a clear list, safe, cheap, with what to write down and what result to expect); 4 solve problems (8 P or F, some with numbers); 5 report and quiz. We study the world God made by looking closely, measuring and testing. Give real evidence. For very old things say “ancient” and give no ages in millions of years. Never mix household cleaners. No open flame without an adult; prefer none.
- **History:** 1 read the lesson; 2 map and timeline (a table G of dates, a sketch map to draw, places to find); 3 read a source of the time (E); 4 discuss and write (both sides, real people, 8 F on dates, people and words); 5 quiz and review. Tell the truth about good and evil in every nation, Christian ones included. Be fair to Catholics, Protestants, Muslims, Jews and every people. Put Africa inside the story, not beside it. Say what we know and how we know it. No lesson for today's party politics.
- **Great Books:** 1 meet the author and the time; 2 read; 3 read and mark the text; 4 discuss the big question of the term (academy.js, the line that starts with ?); 5 write, then quiz. Let the student meet the book itself. Help with old words. Ask what is true, good and beautiful in it, and where the Bible agrees or answers. Never excuse sin to make a book look better, and never teach a modern theory in place of the book.
- **English:** 1 learn the rule; 2 practice it (10 F, easy to hard); 3 find it in a great book (E, then Q); 4 write (T, with a checklist in D); 5 edit, then quiz. Take examples from the Bible, the great books, history and science. Teach the standard rule, and say plainly where good writers differ.

The tenth quiz question still begins "Review:".
