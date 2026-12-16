# Updating this page to a new version of the online manual

The page is built from Line 6's online Helix Stadium manual, which changes with every firmware. Line 6 serves each page as Markdown (`https://manuals.line6.com/en/helix-stadium/v1.5/flags.md`; `https://manuals.line6.com/llms.txt` lists them all), so nothing is crawled or converted from HTML.

| File | What it does |
|---|---|
| `sync.py` | finds what changed, swaps replaced pictures, saves the snapshot |
| `check.py` | checks that every changed line has reached the page |
| `models.py` | compares the Model List with line6.com/helix-stadium-models; `sync.py` runs it |
| `pages/` | the text of the version the page now reflects, one table cell per line |
| `images.tsv` | every picture of that version: source page and name, `cb` (the fingerprint in its address), sha256, our file, and why it must not be swapped by a script |

`W` is `_cctmp.line6-helix-stadium/sync`; commands run from the repo root.

## Steps

1. **Script: compare.** `python3 -I line6-helix-stadium/source/sync.py W`. Takes seconds and downloads only new and changed pictures. Exit 0 means there is nothing to do.
   Read its summary and `W/images.txt`; `W/changes.diff` holds the text edits.
2. **Script: pictures.** The same with `--apply`. It optimises the replaced pictures, puts them in under our file names with their sizes, and draws `W/sheet-NN.png` with each old and new pair. It lists what is left by hand: recoloured diagrams, GIFs, files that stand for two pictures.
3. **Agent (Sonnet): text.** Edits `index.html` from `W/changes.diff` and adds rows to `copy-changes.md`. Over roughly 100 KB of diff, give half the pages to one agent and the rest to the next, one after the other. Its rules:
   - Edit in place. Each heading names its source in `data-src="<page>#<anchor>"`.
   - A published `id` never changes, even when its heading does.
   - Look the passage up in `copy-changes.md` first: a typo fixed here stays fixed. Log new departures, drop rows the source has fixed, recheck the conflicts.
   - A new page becomes a `<section>` at its place in the source's order, with an entry in both `#side-nav` and `#toc-mobile`. Links to the maker's manual or wiki become anchors here.
   - Numbered steps that restart in the source after a picture or a note carry on with `start`.
   - New pictures come from `W/img/`; buttons and numbers shown as pictures become text.
   - Update the revision in the masthead, the footer and the Sources block of `copy-changes.md`.
4. **Script: check.** `python3 -I line6-helix-stadium/source/check.py W`, then the skill's `check_page.py` and `check_columns.mjs`. Settle every `missing`, `fewer`, `elsewhere`, `leftover` and `lost id`; skim `reworded`. `logged` ones are already in `copy-changes.md`. Expected leftovers of the list: the cover page's legal text (`index`) and "Click to show…" toggles.
5. **Agent (Sonnet): look.** Opens `W/sheet-NN.png` against `W/alts.txt` (does the alt still describe the picture, do callout numbers match the text?) and the screenshots of new and heavily changed sections, at 1400 and 390. Edits nothing. Screenshots need a longer limit: `screenshot.mjs <url> <out.png> 1400 240`.
6. **Script: save.** Put our file names for new pictures into the `our file` column of `W/images.tsv`, then run `sync.py W --save`. A fresh compare must exit 0.

## Good to know

- `cb` followed the content of all 1090 pictures that v1.4 and v1.5 share. If it ever disappears from the addresses, `sync.py` downloads everything and compares sha256 instead.
- An empty `our file` means the page sets the picture as text, or nobody recorded the file.
- The same sentence often stands on two source pages: check which `data-src` you are editing.
- `check.py` can't see order, bold, link targets or what a picture shows.
- `check_page.py` reports the two `.mp4` files and their posters as unreferenced: it doesn't read `<video>`.
