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
