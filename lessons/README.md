# Lessons Amos dictates

Amos dictates a lesson. Each one becomes a folder: `dictation.md` (his words, unchanged), `lesson.json` (the slides and the script), and the built files.

1. Save the dictation word for word in `NNN-topic/dictation.md`, and add it to the master Google Doc (https://drive.google.com/drive/folders/1m-yM-KFImnKUF53akgfOG-PNlMuOFHQ8). Never delete or rewrite an earlier entry there.
2. Write `lesson.json`. Keep his order and words. Correct math errors and tell him what changed. Mark anything we add with `"added": true`.
3. Check every answer, then run `VOICE=…/en_US-joe-medium.onnx python lessons/build.py NNN-topic`.
4. Transcribe the finished video to check what the voice says, and look at every slide.
5. Put the video and slides in the Drive folder. He uploads to YouTube, or approves a draft first.
   YouTube chapters must each last 10 seconds or more. Description links: CountingToCalculus.org and tinyurl.com/CountingToCalculus.

Voice: Piper "joe" (CC0). Do not use "ryan": its license is non-commercial. In `say`, write "eigh" for the letter a.
