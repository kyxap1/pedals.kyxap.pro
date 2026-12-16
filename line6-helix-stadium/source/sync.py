#!/usr/bin/env python3
"""Compare the online Helix Stadium manual with the snapshot this page was built from.

  python3 -I source/sync.py <workdir>           text in changes.diff, pictures in images.txt, models on screen
  python3 -I source/sync.py <workdir> --apply   put the replaced pictures into ../Images, draw before-after sheets
  python3 -I source/sync.py <workdir> --save    store the new version as the snapshot, when the page is finished

The first form exits 1 when the manual changed. README.md has the procedure.
"""
import concurrent.futures, difflib, hashlib, html, pathlib, re, shutil, subprocess, sys, urllib.parse, urllib.request

SITE = "https://manuals.line6.com"
BASE = f"{SITE}/en/helix-stadium"
IMAGE = re.compile(r'(https://manuals\.line6\.com/__attachments/[^/\s]+/([^?)\s"]+)(?:\?cb=([0-9a-f]+))?[^)\s"]*)')
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
OPTIMIZE = ROOT.parent / ".claude/skills/pdf-manual-to-html/scripts/optimize_images.py"
HEADER = "page\tsource name\tcb\tsha256\tour file\tedited"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), r.url


def normalise(md, version):
    """One table cell per line, no padding, no version and no picture hashes: only real edits show in a diff."""
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    md = IMAGE.sub(lambda m: urllib.parse.unquote(m[2]), md).replace(f"helix-stadium/{version}", "helix-stadium/VERSION")
    md = re.sub(r"-{4,}", "---", md)
    md = re.sub(r"[ \t]+", " ", md)
    md = re.sub(r" ?\| ?", "\n| ", md)
    md = re.sub(r"<br ?/?>", "\n", md)
    return "\n".join(l.strip() for l in md.split("\n") if l.strip(" |-")) + "\n"


def read_tsv(path):
    rows = [l.split("\t") for l in path.read_text().splitlines()[1:]]
    return {(r[0], r[1]): r[2:] for r in rows}


def write_tsv(path, rows):
    path.write_text("\n".join([HEADER] + ["\t".join((*k, *v)) for k, v in sorted(rows.items())]) + "\n")


def compare(work):
    version = get(BASE)[1].rstrip("/").rsplit("/", 1)[-1]
    listing = get(f"{SITE}/llms.txt")[0].decode()
    urls = re.findall(rf"\(({re.escape(BASE)}/{re.escape(version)}(?:/[a-z0-9-]+)?\.md)\)", listing)
    if len(urls) < 40:
        sys.exit(f"llms.txt lists only {len(urls)} pages of {version}: the site changed, fix this script")
    shutil.rmtree(work, ignore_errors=True)
    (work / "pages").mkdir(parents=True)
    (work / "img").mkdir()

    new, where = {}, {}
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for url, (md, _) in zip(urls, pool.map(get, urls)):
            page = "index" if url.endswith(f"/{version}.md") else url.rsplit("/", 1)[-1][:-3]
            new[page] = normalise(md.decode(), version)
            (work / "pages" / f"{page}.md").write_text(new[page])
            for address, name, cb in IMAGE.findall(md.decode()):
                where.setdefault((page, urllib.parse.unquote(name)), (address, cb))

        # cb in a picture's address follows its content; without one the file itself is hashed
        known = read_tsv(HERE / "images.tsv")
        fetch = [k for k, (_, cb) in where.items() if not cb or k not in known or known[k][0] != cb]
        data = dict(zip(fetch, pool.map(lambda k: get(where[k][0])[0], fetch)))

    old = {f.stem: f.read_text() for f in (HERE / "pages").glob("*.md")}
    diff = []
    for page in sorted(old.keys() | new.keys()):
        a, b = old.get(page, "").splitlines(), new.get(page, "").splitlines()
        diff += difflib.unified_diff(a, b, f"old/{page}", f"new/{page}", lineterm="", n=1)
    (work / "changes.diff").write_text("\n".join(diff) + "\n" if diff else "")

    by_sha = {v[1]: v[2:] for v in known.values() if v[2]}
    rows, report = {}, []
    for key, (_, cb) in where.items():
        before = known.get(key)
        if key not in data:
            rows[key] = before
            continue
        sha = hashlib.sha256(data[key]).hexdigest()
        if before and before[1] == sha:
            rows[key] = [cb, sha, *before[2:]]
            continue
        # a new place for a picture the page already has needs no work on the file
        local, edited = before[2:] if before else by_sha.get(sha, ["", ""])
        rows[key] = [cb, sha, local, edited]
        saved = f"{sha[:8]}_{key[1]}"
        (work / "img" / saved).write_bytes(data[key])
        kind = "replaced" if before else "known" if local else "new"
        report.append((kind, *key, local or "-", edited or "-", saved))
    report += [("removed", *k, v[2] or "-", "-", "") for k, v in known.items() if k not in where]
    write_tsv(work / "images.tsv", rows)
    (work / "images.txt").write_text("".join("\t".join(r) + "\n" for r in sorted(report)))

    print(f"manual {version}: {len(urls)} pages, {sum(l[:1] in '+-' for l in diff)} changed lines in changes.diff, "
          f"{len(report)} pictures in images.txt, {len(data)} of {len(where)} pictures downloaded")
    models = subprocess.run([sys.executable, "-I", HERE / "models.py"]).returncode
    sys.exit(bool(diff or report or models))


def apply(work):
    rows = read_tsv(work / "images.tsv")
    todo, by_hand = {}, []
    for line in (work / "images.txt").read_text().splitlines():
        kind, page, name, local, edited, saved = line.split("\t")
        if kind != "replaced" or local == "-":
            continue
        others = {v[1] for v in rows.values() if v[2] == local}
        if edited != "-":
            by_hand.append(f"{local}: {edited}; new original img/{saved}")
        elif len(others) > 1:
            by_hand.append(f"{local}: also stands for another picture that did not change; new original img/{saved}")
        else:
            todo[local] = work / "img" / saved

    site = work / "site"
    shutil.rmtree(site, ignore_errors=True)
    (site / "Images").mkdir(parents=True)
    (site / "index.html").write_text("")
    for local, source in todo.items():
        target = site / "Images" / local
        if source.suffix.lower() == target.suffix.lower():
            shutil.copy(source, target)
        else:
            subprocess.run(["magick", source, target], check=True)
    page = (ROOT / "index.html").read_text()
    if todo:
        subprocess.run([sys.executable, OPTIMIZE, site], check=True)
        pairs = []
        for local in sorted(todo):
            before = work / "site" / f"old_{local}"
            shutil.copy(ROOT / "Images" / local, before)
            pairs += [before, site / "Images" / local]
        for n in range(0, len(pairs), 12):
            subprocess.run(["magick", "montage", "-font", "/System/Library/Fonts/Supplemental/Arial.ttf", "-label", "%f %wx%h",
                            *pairs[n:n + 12], "-tile", "4x", "-geometry", "480x>+6+6", "-background", "white",
                            work / f"sheet-{n // 12 + 1:02}.png"], check=True)
        for local in todo:
            shutil.copy(site / "Images" / local, ROOT / "Images" / local)
            size = subprocess.run(["magick", "identify", "-format", "%w %h", site / "Images" / local],
                                  check=True, capture_output=True, text=True).stdout.split()
            page = re.sub(rf'<img [^>]*src="Images/{re.escape(local)}"[^>]*>',
                          lambda m: re.sub(r'height="\d+"', f'height="{size[1]}"', re.sub(r'width="\d+"', f'width="{size[0]}"', m[0])), page)
        (ROOT / "index.html").write_text(page)

    alts = dict(re.findall(r'<img [^>]*src="Images/([^"]+)" alt="([^"]*)"', page))
    (work / "alts.txt").write_text("".join(f"{l}\t{html.unescape(alts.get(l, '(not on the page)'))}\n" for l in sorted(todo)))
    print(f"{len(todo)} pictures replaced: check sheet-*.png (old, new) against alts.txt")
    print("\n".join(["by hand:"] + by_hand) if by_hand else "nothing left by hand")


def save(work):
    rows = read_tsv(work / "images.tsv")
    files = {p.name for p in (ROOT / "Images").iterdir()}
    gone = sorted({v[2] for v in rows.values() if v[2] and v[2] not in files})
    if gone:
        sys.exit(f"images.tsv names files that are not in Images/: {gone}")
    write_tsv(HERE / "images.tsv", rows)
    for f in (HERE / "pages").glob("*.md"):
        f.unlink()
    for f in (work / "pages").glob("*.md"):
        shutil.copy(f, HERE / "pages")
    print("snapshot saved; new pictures without our file name:",
          [k[1] for k, v in rows.items() if not v[2] and (work / "img" / f"{v[1][:8]}_{k[1]}").exists()])


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__.strip())
    {"": compare, "--apply": apply, "--save": save}[sys.argv[2] if len(sys.argv) > 2 else ""](pathlib.Path(sys.argv[1]).resolve())
