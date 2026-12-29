# Counting to Calculus portal

Students log in with an email and password, open a topic, watch the video, use its materials and record a score out of 10. 9 or 10 counts as mastered.

- `index.html`, `portal.css`, `portal.js`: the site. `supabase.js` is the Supabase library, version 2.121.0.
- Database: Supabase project `nwwaavrorxzeclqlelew`. Tables: `portal_courses` (Volumes 1, 2 and 3, and the three Nigerian books; AP, CLEP, SAT, ACT and science courses go in the same table), `portal_topics` (381 topics: 145, 111 and 125; ids are `1.4`, `v2-14`, `v3-44`), `portal_materials` (videos, slides, worksheets, tools), `portal_progress` (each person's own ticks and scores). Only signed-in people can read topics and materials. Nobody can read another person's progress.
- Colours: royal blue #1B3A8A, gold #D4A017, orange #E87722, white. Always a white background.
- `#progress` shows all 49 chapters, by volume: gold is mastered, orange outline is started.
- Private files: Supabase storage bucket `portal` (not public). Only signed-in people can open them, with links that last six hours. In the materials list they are written `portal:book/1.4.pdf`. Folders: `book` (one PDF for each textbook section, chapter reviews, answers), `summary` (full Handbook history pages, 328 topics), `slides` (PDF and PowerPoint, speaker notes removed), `text/history.json`.
- `files.py FOLDER SLIDES_FOLDER` cuts those files from the finished books and decks. `history.py FOLDER` collects The Story, Used Today and Out in the World for all 381 topics from the textbook source (Volumes 2 and 3 have no Out in the World). Both need the books built first (`bash foundations/build.sh us 3` and the Handbook).
- The files come from Draft 3 of the American edition. When the book changes, run both again and replace the files in the bucket. Nobody has upload rights through the site: add a temporary insert policy for one test account, upload, then remove both.
- Slides: `books/clear-edition/slides/build.py FOLDER all` makes a PDF deck from the textbook for every topic without its own deck (366 decks, about 4 minutes). Editable decks for 1.7 to 1.14 are in `lessons/decks`. When Amos dictates a topic, its new deck replaces the book deck.
- The Nigerian books: Primary 1 to 6 (ids `p-1.4`, 108 lessons), Primary 1 to JSS 3 (`j-1.4`, 145 lessons with the same numbers as Volume 1) and SS 1 to SS 3 (`s-1.4`, 90 lessons, starting with a 15-lesson review), then 12 practice papers (`p-E1`, `j-E1`, `s-E1` and so on). People choose their books at the top of Lessons and My progress. The choice stays on the device, and opening a lesson switches to its book.
- `nigeria.py` makes everything for them from the finished v7 books (kept outside this repository): run it with `--topics`, then `books/clear-edition/slides/nigeria.py` for the decks, then again with `--files`. It writes the private files and `rows.json` for the database. JSS lessons use the Volume 1 stories, videos and worksheets. `VID` in `nigeria.py` says which Primary and SS lessons share a Volume 1 video: when a video is added to `materials.py`, add its line there too.
- `practice-e.js` gives self-marking practice to all 108 Primary lessons, all 145 JSS lessons and the 15 SS review lessons. `practice-f.js` and `practice-g.js` cover the other 75 SS lessons (three separate checkers solved 1,115 of those questions again; one rounding mistake was found and fixed). The Nigerian books show British spelling; `SPELL` in `portal.js` changes only what is shown. Some JSS questions still use dollars and miles.
- The placement test is written with Volume 1 lessons. `place_` and `PRI` in `portal.js` turn its result into the matching Primary, JSS or SS lesson.
- `#place` is the placement test, open without an account. `place.js` holds the questions (3 for each of the 15 chapters of Volume 1, new numbers each time) and the marking. Each chapter gets two questions, and a third if the student gets one right and one wrong. The test ends after two chapters in a row with gaps. The starting lesson is the first missed lesson of the first chapter with a gap, or that chapter's first lesson if everything in it was missed. Results go to `portal_placement` (own rows only), and the lessons page then starts there. If you change a question, raise `VERSION`.
- `#p=1.4` is practice that marks itself, for all 145 lessons of Volume 1. `practice.js` is the engine (making, marking, pictures). `practice-a.js` to `practice-d.js` hold five skills for each lesson, 725 in all, with new numbers each time. A set is 10 questions, two for each skill, with the working after each answer. 9 or 10 is mastered. Only a full set changes the score, and the best score is kept. "Practice what I missed" gives two new questions for each missed skill. An unfinished set stays on the device. Volumes 2 and 3 still use the score buttons.
- Check the practice: `node checks/practice_dump.js 250` makes 181,250 questions and checks their form. `node checks/practice_dump.js dump 4. 2` prints questions, answers and working to solve again by hand. On 29 December 2026 separate checkers solved 1,450 of them without seeing the answers, and all 1,450 matched.
- Check the questions: `node checks/place_dump.js FILE.json`, then `python3 checks/place_check.py FILE.json` solves 13,500 of them again from their words.
- `#join` is Join a class: $200 a spot, buttons 1 to 5 or type a number up to 10. People pay one time or monthly. `PAY` in `portal.js` holds the 20 live Stripe payment links (1 to 10 spots, each way), made on 26 December 2026. To change a price, make new links in Stripe and turn the old ones off. Monthly payers cancel by email to support.
- `materials.py` lists every material. After a lesson is finished, add its line there, run it, and run the SQL it prints. Everything extra we make for a topic goes in as `tool`, `short` or `link`.
- Add a video only after it is public on YouTube. Setting `live` to false hides a material.
- Files in `files/` and the worksheet PDFs open for anyone who has the exact address. Keep book PDFs and decks out of here; they go in the private bucket.
- Accounts are for parents, teachers and students 13 or older. A parent makes the account for a younger child.

Amos decided on 26 December 2026: the portal is free with a login. Books and live classes are the paid part.

Sign-up needs no confirmation email (Confirm email is off in Supabase). For password reset emails, set Supabase's Site URL and Redirect URL to the portal's address and connect SMTP (the Bluehost mailbox). Until then Supabase emails only the project's own team, and reset links open localhost.

## The loop for each topic
Sound, transcript, camera video → slides, finished video, thumbnail, book chapter, Handbook → YouTube, Shorts, social posts → Amazon KDP (the chapter goes into the volume's KDP file) → portal.

Pages anyone can open (`pages.js`):
- The front page: the video, the sign-up form and what the program is. `life-academy.jpg` is the LIFE Academy flyer.
- `#grade`, `#grade=us-3`: lessons by grade for the United States, Nigeria and the United Kingdom. Edit `grades.txt`, then run `python3 grades.py TOPICS.json` to make `grades.js`. The US order follows the Archimedes Standards, with our own topic titles: never copy text from the standards. The Nigerian order comes from schemes of work and still needs a check against the official NERDC document.
- `#academy`, `#s=lit7`: LIFE Academy Online and the 40-week plan of each course. Everything is in `academy.js`, written to be edited by hand. `node checks/academy.js` checks it.

Exam courses (`#c=bio`): 20 AP, CLEP, SAT and ACT courses. `courses.py` cuts the files from the finished exam books and writes the stories to `text/science.json`; `books/clear-edition/slides/exams.py` makes the decks. SAT and ACT reading and writing lessons have no deck. Early Years (ids `e-1` to `e-11`): `early.py`, `books/clear-edition/early`, `slides/early.py`, `practice-h.js`.

The site can be installed on a phone (`manifest.webmanifest` and the icons).

Going online: the Vercel project `counting-to-calculus-portal` is public at https://counting-to-calculus-portal.vercel.app. Pushing does not update it, because the project isn't linked to GitHub. To update it, make a production deployment with two inline files, `sites/portal/vercel.json` (the headers here, plus `"installCommand":""`, `"buildCommand":"bash build.sh"`, `"outputDirectory":"site"`) and `sites/portal/build.sh`, which downloads the site's files from this repository at one commit and checks each file's SHA-1. This works only while the repository is public.

## Daily lessons (`days/`)

`days/lit7-1.txt` holds the 40 lessons of grade 7 Great Books, term 1 (The Pilgrim's Progress). Edit it, then run `cd days && python3 days.py`. The script stops you if a quotation is not in the book, an old word is not in that day's reading, or a section is missing. `days/pilgrim.py` makes the text of the book from Project Gutenberg 131. To open a new term, add its file to `OPEN` in `academy.js` and its book to `BOOKFILE` in `pages.js`. Pages: `#d=lit7-1.1` (week.day). Finished days and quiz scores are in the table `portal_days` (each student sees only their own rows).

`days/pfin-1.txt`, `days/pfin-2.txt` (Personal Finance) and `days/ent-1.txt`, `days/ent-2.txt` (Entrepreneurship) hold terms 1 and 2 of the business courses. Term 2 days are numbered 9.1 to 16.5. They have no set book. Edit one, then run `cd days && python3 lessons.py pfin-1`. Each line starts with a letter; line 2 of `pfin-1.txt` gives the meanings. The script works out every sum and practice answer again. Give it a folder with the source books as .txt (Project Gutenberg 10, 2376, 20203, 43855) and it also checks every exact quotation. The U.S. tax figures in weeks 2, 3 and 8 are for 2027: check them each November.

## Exams, business and dual credit (`exams.js`)

`exams.js` holds a page for each AP and CLEP exam without full lessons (`#x=ap-biz`), and the LeTourneau University dual credit list (`#dual`). Check the exam pages each August and the LeTourneau list each term. `node checks/exams.js` checks the counts (42 AP, 34 CLEP) and the links. When an exam gets full lessons, delete it from `exams.js` and add it to `EXAMS` in `academy.js`.
