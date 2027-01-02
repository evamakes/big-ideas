# Unscroll

A weekly reading magazine, built as a portrait A4 PDF for printing or reading on screen.

- `feeds.txt`: where articles come from. Add any Substack as `https://name.substack.com/feed`.
- `python3 fetch.py 7`: lists everything those feeds published in the last 7 days.
- `issues/01/`: one folder per issue. `pages.html` is the words, `issue.json` the puzzles and file name, `art.py` the drawings, `story.html` the full-length story.
- `python3 build.py issues/01`: makes the A4 PDF and a one-page phone edition (`.html`). It stops and names the page if any text doesn't fit.
- `shelf.py` prints a finished issue's contents, songs and dates, and saves its cover, for a shelf of past editions.
- `fulltext.py` saves a complete article from its feed, and `sky.py` gives planet dates.

Needs Python 3 with `segno`, `pypdf` and `ephem`, `pdftotext`, and Node with Playwright and Chromium.

How to make an issue: see `EDITOR.md`. Full article text and PDFs stay on the machine that builds them and are never committed.

Fonts (Young Serif, Newsreader, Familjen Grotesk) are under the SIL Open Font License.
