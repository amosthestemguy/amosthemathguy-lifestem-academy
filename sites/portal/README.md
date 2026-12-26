# Counting to Calculus portal

Students log in with an email and password, open a topic, watch the video, use its materials and record a score out of 10. 9 or 10 counts as mastered.

- `index.html`, `portal.css`, `portal.js`: the site. `supabase.js` is the Supabase library, version 2.121.0.
- Database: Supabase project `nwwaavrorxzeclqlelew`. Tables: `portal_topics` (the 145 topics of Volume 1), `portal_materials` (videos, slides, worksheets, tools), `portal_progress` (each person's own ticks and scores). Only signed-in people can read topics and materials. Nobody can read another person's progress.
- Colours: royal blue #1B3A8A, gold #D4A017, orange #E87722, white. Always a white background.
- `#progress` shows all 15 chapters: gold is mastered, orange outline is started.
- Private files: Supabase storage bucket `portal` (not public). Only signed-in people can open them, with links that last six hours. In the materials list they are written `portal:book/1.4.pdf`. Folders: `book` (one PDF for each textbook section, chapter reviews, answers), `summary` (full Handbook history pages, 92 topics), `slides` (PDF and PowerPoint, speaker notes removed), `text/history.json`.
- `files.py FOLDER` cuts those files from the finished books and decks. `history.py FOLDER` collects The Story, Used Today and Out in the World for all 145 topics from the textbook source. Both need the books built first (`bash foundations/build.sh us 3` and the Handbook).
- The files come from Draft 3 of the American edition. When the book changes, run both again and replace the files in the bucket. Nobody has upload rights through the site: add a temporary insert policy for one test account, upload, then remove both.
- `materials.py` lists every material. After a lesson is finished, add its line there, run it, and run the SQL it prints. Everything extra we make for a topic goes in as `tool`, `short` or `link`.
- Add a video only after it is public on YouTube. Setting `live` to false hides a material.
- Files in `files/` and the worksheet PDFs open for anyone who has the exact address. Keep book PDFs and decks out of here; they go in the private bucket.
- Accounts are for parents, teachers and students 13 or older. A parent makes the account for a younger child.

Amos decided on 26 December 2026: the portal is free with a login. Books and live classes are the paid part.

Before families can sign up: connect an email service in Supabase (Authentication, SMTP) and set the Site URL and Redirect URL to the portal's address. Until then Supabase emails only the project's own team.

## The loop for each topic
Sound, transcript, camera video → slides, finished video, thumbnail, book chapter, Handbook → YouTube, Shorts, social posts → Amazon KDP (the chapter goes into the volume's KDP file) → portal.
