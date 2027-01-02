# One book, two editions: how to write a topic

The book is *Counting to Calculus, Volume 1* in America and *Mathematics: Primary 1 to JSS 3* in Nigeria. The lessons are the same in both. The readers are 9 to 11 years old, all over the world.

Amos says: "keeping the simplicity ... the simplicity is key", and: imagine a child who loves being outside, sports, hunting and fishing, space, rockets, cars, basketball shoes; who wants to know the careers that serve people, how money works, how space works, science, technology, engineering, mathematics and medicine. The book is for everybody.

**Copy the look of `foundations/topics/01-10.tex` and `vol1/03-01.tex`.** Macros are in `ctc.sty` and `foundations/foundations.sty`. All rules in `GUIDE.md` (the one above this folder) still hold: short, no chatter, standard methods, every step shown. Differences and additions:

## Each new topic: `foundations/topics/CC-TT.tex` (two digits each)
1. `\topic{C.T}{Title}` exactly as in `contents.tsv` (`\chap{C}{Title}` line before it only in the first topic of chapters 0, 9, 10, 11, 12, 13, 14).
2. `definitions` (1 to 4 words, in words a 10-year-old reads easily). `\key{}`: the one rule.
3. 8 to 14 examples under `\skill{}` headings, in a pattern, one change at a time. The first example of a skill explains every step; notes stay under about 8 words.
4. A picture (`\exfig`, or a centred tikz) ONLY when it shows the mathematics. Correct and to scale. No decoration inside lessons.
5. `\words{...}` once, if another country uses another name (HCF = GCF; index = exponent; BODMAS = PEMDAS; standard form = scientific notation; factorise = factor; trapezium = trapezoid; anticlockwise = counterclockwise; simultaneous equations = system of equations...). American spelling elsewhere; main words as in Volume 1 (GCF, LCM, PEMDAS, exponent).
6. ONE `\world{Place, Country}{icon}{problem}{solution}`: a real problem a child finds exciting, using this lesson's skill. At most 45 words of problem. `icon` is a file name in `foundations/icons/` (no .pdf). Vary the country and the theme (sport, space, animals, fishing, camping, cars, rockets, farming, medicine, firefighting, police, building, money and small business, computers). Use many countries: Nigeria, Ghana, Kenya, Egypt, USA, England, Germany, Switzerland, India, China, Japan, Brazil, Dubai...
7. Story: `\story{vol2/05-038}{Volume 2, entry 38}` if a fitting note exists in `history/vol2` or `history/vol3` (read it: it must fit this age and topic), otherwise `\storynote{two or three short sentences}{used today}`. Only facts you are sure of; the old book's "History" part (see lesson.py) is a good start. The same story must not appear twice in your set.
8. `practice`: 12 to 16 problems, easy to harder, the same kinds as the examples, 2 or 3 of them short real-life problems.
About 3 pages per topic. A topic that joins several old lessons may take 4 or 5.

**Everything in the old lessons must be covered.** For each topic, `contents.tsv` lists the lessons of the old books it must contain. Read each one: `python3 /tmp/claude-0/s/974853094406/scratchpad/uni/lesson.py 14 87` (book 14 = Primary 1 to JSS 3) and `... 15 87` (book 15 = Primary 1 to 6). Every skill and rule there gets at least one example here. Take over good problems; write the rest new. Do not copy the prose. Volume 2 and 3 topics named in the last column show how the same skill was done there; make it shorter and plainer for this age.

## Missions: `foundations/missions/CC.tex`, one per chapter (1 or 2 pages)
`\mission{Title}{icon}{one or two sentences that set the scene}` then a `facts` box (a small table or list of true facts), a picture to scale if it helps, then `\begin{practice}[1]` with 7 to 9 problems that use the skills of the whole chapter in one adventure, easy to harder, answers in `\pr`. For chapters 0, 9 to 14 begin with 2 worked `\ex` (they have no other word-problem page).

## True facts you may use (use other real-world numbers only if you are certain; otherwise invent an ordinary situation: "a shop", "a boat", "Ada")
Space: Karman line, the edge of space, 100 km. International Space Station about 400 km up, about 28,000 km/h, about 16 trips round Earth a day. Moon 384,400 km away, 3,474 km across. Earth 12,742 km across, 40,075 km round the equator. Sun about 150 million km away. Light travels about 300,000 km each second. Mars year 687 Earth days. Saturn V rocket 110.6 m tall. Apollo 11 landed 20 July 1969. Things weigh about one sixth as much on the Moon. Airliners cruise about 11 km up.
Buildings: Burj Khalifa (Dubai) 828 m; Merdeka 118 (Kuala Lumpur) 679 m; Eiffel Tower (Paris) 330 m; Great Pyramid (Egypt) first 146.6 m high, base 230 m; Washington Monument 169 m; Elizabeth Tower "Big Ben" (London) 96 m; Golden Gate Bridge main span 1,280 m.
Earth: Everest 8,849 m; Kilimanjaro (Tanzania) 5,895 m; deepest sea about 10,935 m; Nile 6,650 km; Niger River 4,180 km; Nigeria 923,768 square km, 36 states and Abuja.
Sport: basketball hoop 10 ft (3.05 m), NBA court 94 ft by 50 ft; soccer goal 7.32 m by 2.44 m, common pitch 105 m by 68 m, penalty spot 11 m; marathon 42.195 km; Olympic pool 50 m by 25 m; cricket pitch 20.12 m; Usain Bolt 100 m in 9.58 s (Berlin 2009); Tobi Amusan of Nigeria 100 m hurdles in 12.12 s (2022).
Body: 206 bones in an adult; adult heart at rest 60 to 100 beats a minute; about 5 litres of blood in an adult; body temperature about 37 degrees C. Sound about 343 m/s in air.
Clock at noon in London in winter: Lagos 1 pm, Zurich 1 pm, Dubai 4 pm, Delhi 5:30 pm, Beijing 8 pm, New York 7 am, Denver 5 am.
People: Euler (Basel, Switzerland, 1707), Gauss (Brunswick, Germany, 1777), Newton (England), Ramanujan (India, 1887), Brahmagupta (India, 628), al-Khwarizmi (Baghdad, about 820), Liu Hui (China, 263), Fibonacci (Pisa, 1202), Eratosthenes (Alexandria), Chike Obi, James Ezeilo and Grace Alele-Williams (Nigeria), Katherine Johnson (NASA).
Prices and exchange rates are invented: write "Use 1 dollar = 1,500 naira for this problem". Money: use naira (`\naira`, works in and out of math), dollars `\$`, pounds `\pounds`, euros (`\texteuro`), rupees, yuan (in words); say the country.

## Never
No promises about grades or exams. No gambling, alcohol, weapons aimed at people, or medical advice. Hunting and fishing are fine and are done with a parent and by the rules. No real child's name. Use names from many countries. Never give ages of things in the tens of thousands of years.

## Checking (required)
- `foundations/checks/CC-TT.py` (missions: `mCC.py`): compute every example, world problem and practice answer from the problem itself with `assert`; list picture and proof items in a comment. Keep it compact. Run it.
- `foundations/one.sh foundations/topics/CC-TT.tex` must print only the page count. Then LOOK at `out/f_CC-TT.png`. Fix anything wrong, crowded, cut off or ugly; labels must not touch lines.
- LaTeX: in `\ex` the left column is math (use `\text{}`), the right is text. Numbers over 999 in math: `1{,}000`.
