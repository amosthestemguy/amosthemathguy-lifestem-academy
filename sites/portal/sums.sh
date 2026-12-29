#!/bin/bash
# Lists every file of the live site with its SHA-1 -> sums.txt. Run it, commit, then deploy (see README, "Going online").
cd "$(dirname "$0")"
D=$(node -e 'const A=require("./academy.js");console.log(Object.values(A.OPEN).join(" "))')
# books read inside the open terms (field "text" of a term file)
B=$(node -e 'const fs=require("fs");global.window=global;global.DAYS={};global.TEXTS={};const A=require("./academy.js"),o=new Set;for(const f of new Set(Object.values(A.OPEN))){(0,eval)(fs.readFileSync(f,"utf8"))}for(const t of Object.values(DAYS))if(t.text)o.add("days/"+(t.text==="pp"?"pilgrim":t.text)+".js");console.log([...o].join(" "))')
for f in $D $B; do git ls-files --error-unmatch $f >/dev/null || { echo "not in git: $f"; exit 1; }; done
sha1sum index.html portal.css portal.js pages.js grades.js academy.js exams.js $D $B place.js practice.js practice-?.js supabase.js supabase.LICENSE.txt archivo-latin-wght-normal.woff2 manifest.webmanifest icon-*.png life-academy.jpg files/prime-number-explorer.html > sums.txt
wc -l sums.txt; sha1sum sums.txt
