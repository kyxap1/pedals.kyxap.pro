#!/usr/bin/env bash
# Re-crawl the online Helix Stadium manual into <workdir> and diff its text
# dump against pages/, the snapshot this page was built from. Each heading in
# index.html names its source as data-src="<page>#<anchor>".
#   source/sync.sh _cctmp.line6-helix-stadium/sync
# After the page is updated, copy <workdir>/pages/*.md over pages/.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
work=${1:?usage: sync.sh <workdir>}
base=https://manuals.line6.com/en/helix-stadium/live
mkdir -p "$work/html" "$work/pages"

declare -A seen=()
queue=(index)
while ((${#queue[@]})); do
  p=${queue[0]}; queue=("${queue[@]:1}")
  [[ -n ${seen[$p]+x} ]] && continue
  seen[$p]=1
  url=$base/$p; [[ $p == index ]] && url=$base
  timeout 30 curl -sfL -o "$work/html/$p.html" "$url"
  for q in $(grep -o 'helix-stadium/live/[a-z0-9-]*' "$work/html/$p.html" | sed 's/.*live\///' | sort -u); do
    [[ -z ${seen[$q]+x} ]] && queue+=("$q")
  done
done

for f in "$work"/html/*.html; do
  python3 "$here/simplify.py" "$f" | sed 's/ \{2,\}/ /g; s/[[:space:]]*$//' | grep -v '^$' \
    > "$work/pages/$(basename "$f" .html).md"
done

# exit status 1 means the manual changed
diff -ru "$here/pages" "$work/pages"
