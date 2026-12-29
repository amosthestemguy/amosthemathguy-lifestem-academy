# Counting to Calculus portal

Students log in with an email and password, open a topic, watch the video, use its materials and record a score out of 10. 9 or 10 counts as mastered.

- `index.html`, `portal.css`, `portal.js`: the site. `supabase.js` is the Supabase library, version 2.121.0.
- Database: Supabase project `nwwaavrorxzeclqlelew`. Tables: `portal_courses` (Volumes 1, 2 and 3 now; AP, CLEP, SAT, ACT and science courses go in the same table), `portal_topics` (381 topics: 145, 111 and 125; ids are `1.4`, `v2-14`, `v3-44`), `portal_materials` (videos, slides, worksheets, tools), `portal_progress` (each person's own ticks and scores). Only signed-in people can read topics and materials. Nobody can read another person's progress.
- Colours: royal blue #1B3A8A, gold #D4A017, orange #E87722, white. Always a white background.
- `#progress` shows all 49 chapters, by volume: gold is mastered, orange outline is started.
- Private files: Supabase storage bucket `portal` (not public). Only signed-in people can open them, with links that last six hours. In the materials list they are written `portal:book/1.4.pdf`. Folders: `book` (one PDF for each textbook section, chapter reviews, answers), `summary` (full Handbook history pages, 328 topics), `slides` (PDF and PowerPoint, speaker notes removed), `text/history.json`.
- `files.py FOLDER SLIDES_FOLDER` cuts those files from the finished books and decks. `history.py FOLDER` collects The Story, Used Today and Out in the World for all 381 topics from the textbook source (Volumes 2 and 3 have no Out in the World). Both need the books built first (`bash foundations/build.sh us 3` and the Handbook).
- The files come from Draft 3 of the American edition. When the book changes, run both again and replace the files in the bucket. Nobody has upload rights through the site: add a temporary insert policy for one test account, upload, then remove both.
- Slides: `books/clear-edition/slides/build.py FOLDER all` makes a PDF deck from the textbook for every topic without its own deck (366 decks, about 4 minutes). Editable decks for 1.7 to 1.14 are in `lessons/decks`. When Amos dictates a topic, its new deck replaces the book deck.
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

Going online: the Vercel project `counting-to-calculus-portal` is public at https://counting-to-calculus-portal.vercel.app. Pushing does not update it, because the project isn't linked to GitHub. To update it, make a production deployment with two inline files, `sites/portal/vercel.json` (the headers here, plus `"installCommand":""`, `"buildCommand":"bash build.sh"`, `"outputDirectory":"site"`) and `sites/portal/build.sh`, which downloads the site's files from this repository at one commit and checks each file's SHA-1. This works only while the repository is public.
