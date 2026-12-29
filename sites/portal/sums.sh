#!/bin/bash
# Lists every file of the live site with its SHA-1 -> sums.txt. Run it, commit, then deploy (see README, "Going online").
cd "$(dirname "$0")"
D=$(node -e 'const A=require("./academy.js");console.log(Object.values(A.OPEN).join(" "))')
B=$(for t in pilgrim dream crusoe; do [ -f days/$t.js ] && git ls-files --error-unmatch days/$t.js >/dev/null 2>&1 && echo days/$t.js; done)
sha1sum index.html portal.css portal.js pages.js grades.js academy.js exams.js $D $B place.js practice.js practice-?.js supabase.js supabase.LICENSE.txt archivo-latin-wght-normal.woff2 manifest.webmanifest icon-*.png life-academy.jpg files/prime-number-explorer.html > sums.txt
wc -l sums.txt; sha1sum sums.txt
