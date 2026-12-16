#!/usr/bin/env python3
"""Compare the page's Helix Stadium Model List with line6.com/helix-stadium-models.

  python3 -I source/models.py     exits 1 and prints the rows only one side has
"""
import html, pathlib, re, sys, urllib.request

URL = "https://line6.com/helix-stadium-models/"


def text(cell):
    cell = re.sub(r"<[^>]+>", "", re.sub(r"</p>|<br[^>]*>", " ", cell))
    return re.sub(r"\s+(?=[®™])", "", re.sub(r"\s+", " ", html.unescape(cell))).strip()


def rows(markup):
    table, out = "", []
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", markup, re.S):
        cells = [text(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, re.S)]
        if len(cells) != 4:
            continue
        if cells[1] == "Subcategory":
            table = cells[0]
        else:
            out.append((table, *cells))
    return out


def key(row):
    return re.sub(r"[^a-z0-9|÷]", "", "|".join(row).lower())


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    site = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    site = re.sub(r"<!--.*?-->", "", site[site.index("<!--AMP MODELS-->"):], flags=re.S)
    # each model name sits in a one-row table of its own, beside its icon
    site = re.sub(r"<td>\s*<table>(.*?)</table>\s*</td>",
                  lambda m: "<td>" + re.sub(r"</?t[dr][^>]*>", " ", m[1]) + "</td>", site, flags=re.S)
    page = (pathlib.Path(__file__).resolve().parent.parent / "index.html").read_text()
    page = page[page.index('id="helix-stadium-model-list"'):]
    page = page[:page.index("</section>")]
    # a typo on the site, spelled right on the page
    site = site.replace("Electo-Voice", "Electro-Voice")
    theirs, ours = rows(site), rows(page)
    if len(theirs) < 400:
        sys.exit(f"only {len(theirs)} models read from {URL}: its markup changed, fix this script")
    a, b = {key(r) for r in theirs}, {key(r) for r in ours}
    missing, extra = [r for r in theirs if key(r) not in b], [r for r in ours if key(r) not in a]
    for label, found in (("only on the site", missing), ("only on the page", extra)):
        for r in found:
            print(f"{label}: {' | '.join(r)}")
    print(f"{len(theirs)} models on the site, {len(ours)} on the page")
    sys.exit(bool(missing or extra))


if __name__ == "__main__":
    main()
