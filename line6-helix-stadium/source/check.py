#!/usr/bin/env python3
"""Check that the edits in <workdir>/changes.diff have reached index.html.

  python3 -I source/check.py <workdir>

missing    an added line is nowhere on the page
fewer      the source says it more often than the page: one of the places is wrong, or its cells were merged
elsewhere  it is there, but not in the section built from its source page
reworded   most of it is there: a typo fixed here, or a botched edit; [words] are the ones not found
logged     reworded, and copy-changes.md has the words in question
leftover   a removed line is still on the page
lost id    a published heading id is gone (against git HEAD)
A reader settles the hits: the script can't tell a deliberate change from a mistake.
Pictures, links' targets, order and bold are not checked.
"""
import html, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent


def words(s):
    s = re.sub(r"!\[[^\]]*\]\([^)\n]*\)", " ", s)
    s = re.sub(r"\]\([^)\s]*\)", "]", s)
    s = re.sub(r"</?[a-z][^>]*>", " ", html.unescape(s))
    return re.findall(r"[a-z0-9]+", re.sub(r"['’`]", "", s.lower()))


def main():
    work = pathlib.Path(sys.argv[1])
    page = (ROOT / "index.html").read_text()
    ours, cur = {}, "index"
    for part in re.split(r"(?=<h[1-6][^>]*data-src=)", page[page.index("<main"):page.index("<footer")]):
        if m := re.match(r'<h[1-6][^>]*data-src="([^"#]+)', part):
            cur = m[1]
        ours.setdefault(cur, []).extend(words(re.sub(r"<(?=/?(?:p|li|t[dhr]|br|div|h\d|figcaption|ul|ol)\b)", " <", part)))
    ours = {k: f" {' '.join(v)} " for k, v in ours.items()}
    everything = " ".join(ours.values())
    grams = {k: {tuple(w[i:i + 3]) for i in range(len(w) - 2)} for k, v in ours.items() for w in [v.split()]}
    source = {f.stem: f" {' '.join(words(f.read_text()))} " for f in (work / "pages").glob("*.md")}

    log = f" {' '.join(words((ROOT / 'copy-changes.md').read_text()))} "

    hits, checked, name = [], 0, ""
    for line in (work / "changes.diff").read_text().splitlines():
        if line.startswith(("--- ", "+++ ")):
            name = line.split("/", 1)[1]
            continue
        w = words(re.sub(r"^\s*\d+\.\s", "", line[1:]))
        if line[0] not in "+-" or not w or "youtu" in line:
            continue
        checked += 1
        text, here = f" {' '.join(w)} ", ours.get(name, "")
        if line[0] == "-":
            if len(w) > 2 and text in here and text not in source.get(name, ""):
                hits.append(("leftover", name, line[1:]))
        elif len(w) > 4 and 0 < here.count(text) < source[name].count(text):
            hits.append(("fewer", name, f"{here.count(text)} of {source[name].count(text)}: {line[1:]}"))
        elif text not in here:
            mine = {tuple(w[i:i + 3]) for i in range(len(w) - 2)}
            share = len(mine & grams.get(name, set())) / len(mine) if mine else 0
            kind = "elsewhere" if len(w) > 3 and text in everything else "reworded" if share >= .6 else "missing"
            if kind == "reworded":
                found = {j for i in range(len(w) - 2) if tuple(w[i:i + 3]) in grams[name] for j in range(i, i + 3)}
                gaps = [i for i in range(len(w)) if i not in found]
                runs = [(i, next(j for j in range(i, len(w) + 1) if j not in gaps)) for i in gaps if i - 1 not in gaps]
                if not runs:
                    continue
                # with a neighbour, so that a lone "the" doesn't count as logged
                if all(any(f" {' '.join(w[c:d])} " in log for c, d in ((max(a - 1, 0), b), (a, b + 1)) if d - c > b - a) for a, b in runs):
                    kind = "logged"
                line = "+" + " … ".join(f"{' '.join(w[max(0, a - 4):a])} [{' '.join(w[a:b])}] {' '.join(w[b:b + 4])}" for a, b in runs)
            hits.append((kind, name, line[1:]))

    head = subprocess.run(["git", "-C", ROOT, "show", "HEAD:./index.html"], check=True, capture_output=True, text=True).stdout
    ids = [set(re.findall(r' id="([^"]+)"', s)) for s in (head, page)]
    hits += [("lost id", "", i) for i in sorted(ids[0] - ids[1])]
    for h in sorted(hits):
        print("\t".join(h))
    print(f"{checked} changed lines checked, {len(hits)} to look at", file=sys.stderr)
    sys.exit(bool(hits))


if __name__ == "__main__":
    main()
