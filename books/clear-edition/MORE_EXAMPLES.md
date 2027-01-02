# Adding examples to Volumes 2 and 3

Amos: "give more examples even ... step-by-step explanations that allow for them to see the patterns, because I want them to get the patterns."

For each topic file: add **4 worked examples in Volume 2, 3 in Volume 3**. Skip `*-999.tex` (word problems).
- Put each one inside the `\skill{}` group it belongs to, after the examples there, so the pattern goes on one small step at a time. First choose skills with fewer than 3 examples, then skills that the practice problems test but no example shows.
- One of the added examples in each topic is a mistake to find (`A student writes ... What is wrong?`) or a short real-world problem, if the topic has none.
- Same style as the file: `\ex{problem}{math & short note\\ ...}`, or `\exfig` with a picture to scale. Every step has its own line, and **every line has a note**. No jargon. Notes of at most 8 words where possible.
- New numbers. Do not repeat a practice problem or an example already there. Do not change anything else in the file: if you find a mistake, correct it and report it.
- An example number quoted in the text ("in Example 9") must still be right after you insert. Check with grep.
- Add asserts for every new example at the end of the topic's own check file (see `checks/` and the volume's checks) and run it.
- `./build.sh volN/CC-NNN.tex` must print only the page count. Look at the picture of the pages for anything crowded, cut off or ugly.
