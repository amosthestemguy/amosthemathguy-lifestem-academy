# Writing the history notes and the Handbook

Two files for every topic in the textbooks, for example topic `vol1/02-01`:

1. `history/vol1/02-01.note.tex`: the short note printed in the textbook. Amos reads it aloud while recording.
2. `history/vol1/02-01.tex`: the full entry in the *Handbook of the History and Applications of Mathematics*.

## 1. The note
    \note{Two or three short sentences: who, where, when, and what they did.}{One or two sentences: concrete uses.}
45 to 70 words in all. It must sound natural read aloud. It is about THIS topic, not its chapter.

## 2. The Handbook entry (250 to 400 words)
    \entry{2.1}{An Introduction to Integers}
    \begin{hist} two to four short paragraphs \end{hist}
    \begin{people} \item[Brahmagupta (598--668), India] one sentence. \end{people}      (1 to 3 people)
    \begin{used} \item ... \end{used}                                     (3 to 5 uses, at least one with real numbers worked out)
    \trythis{One thing a family or class can do in ten minutes, no special equipment.}
    \sources{...}
The story says what problem people had, how they solved it, and how that became the method in the lesson. Add at least
one more link than the note has: an original source, a worked historical example in modern notation, or how the idea grew.

## Rules
- Plain, short sentences a 12-year-old can follow. No filler, no "fascinating", no em dashes.
- Every name, date, title and "first" must be supported. Start from the pack; check what you are not sure of on the web
  (MacTutor, Britannica, university, museum and library pages, original texts). Leave out what you cannot support.
- Repeated legends (Gauss's sum, Archimedes' bath, Newton's apple, Descartes's fly, Hippasus drowned) must be called stories or left out.
- Say "earliest known" or "first printed", not "invented", unless one person really did. Credit the many cultures involved.
- Exact quotations only when you have read the words in the source; otherwise paraphrase with no quotation marks.
- Very old objects are "ancient history". Give no ages in the tens of thousands of years.
- Uses must be true and specific, with correct arithmetic and correct units. No medical advice, no product advertising.
- \sources lists what you used: author, title, year, or web page name with \url{...}. Always cite at least one source a reader can open.
- Neighbouring topics must not repeat the same story. Pick a different person, object or step for each.
- US context first; Nigerian and African links are welcome where they are true.
- Avoid the word pairs "not only ... but also" and lists of three adjectives.

Look at it: `./build.sh history/vol1/02-01.tex` (Handbook entry) and `./build.sh history/vol1/02-01.note.tex`.
