set -euo pipefail
mkdir -p site; for f in index.html books.css books.js supabase.js supabase.LICENSE.txt archivo-latin-wght-normal.woff2 icon-192.png; do curl -fsSL --retry 3 "$U/$f" -o "site/$f"; done
