# Amazon KDP paperbacks
Build the book first (its own build script makes `out/NAME.tex`), then: `python3 kdp/interior.py NAME`, `python3 kdp/cover.py NAME`, `python3 kdp/check.py NAME`, `python3 kdp/guide.py`.
NAME: primary1-6, primary1-jss3, ss1-ss3, ctc-volume-1, vol2, vol3. Titles and cover text live in `books.py`.
The spine depends on the page count, so rebuild the cover after any change to the interior. Covers fit standard color or black ink on white paper; add `premium` for premium color.
