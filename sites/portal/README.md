# Counting to Calculus portal

Students log in with an email and password, open a topic, watch the video, use its materials and record a score out of 10. 9 or 10 counts as mastered.

- `index.html`, `portal.css`, `portal.js`: the site. `supabase.js` is the Supabase library, version 2.121.0.
- Database: Supabase project `nwwaavrorxzeclqlelew`. Tables: `portal_topics` (the 145 topics of Volume 1), `portal_materials` (videos, slides, worksheets, tools), `portal_progress` (each person's own ticks and scores). Only signed-in people can read topics and materials. Nobody can read another person's progress.
- `materials.py` lists every material. After a lesson is finished, add its line there, run it, and run the SQL it prints. Everything extra we make for a topic goes in as `tool`, `short` or `link`.
- Add a video only after it is public on YouTube. Setting `live` to false hides a material.
- Files in `files/` and the worksheet PDFs open for anyone who has the exact address. Keep paid files and book PDFs out of here. They need private storage.
- Accounts are for parents, teachers and students 13 or older. A parent makes the account for a younger child.

Amos decided on 26 December 2026: the portal is free with a login. Books and live classes are the paid part.

Before families can sign up: connect an email service in Supabase (Authentication, SMTP) and set the Site URL and Redirect URL to the portal's address. Until then Supabase emails only the project's own team.

## The loop for each topic
Sound, transcript, camera video → slides, finished video, thumbnail, book chapter, Handbook → YouTube, Shorts, social posts → Amazon KDP (the chapter goes into the volume's KDP file) → portal.
