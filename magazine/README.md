# Unscroll

A weekly reading magazine, built as a portrait A4 PDF for printing or reading on screen.

- `feeds.txt`: where articles come from. Add any Substack as `https://name.substack.com/feed`.
- `python3 fetch.py 7`: lists everything those feeds published in the last 7 days.
- `issues/01/`: one folder per issue. `pages.html` is the words, `issue.json` the puzzles and file name, `art.py` the drawings, `story.html` the full-length story.
- `python3 build.py issues/01`: makes the PDF. It stops and names the page if any text doesn't fit.

Needs Python 3 with `segno`, and Node with Playwright and Chromium.

## Editorial rules

- 16 pages, so it prints double-sided on 8 sheets.
- Mostly light reading mixed with a few deeper pieces. News gets one page.
- Articles are digests in our own words, with credit, a short quotation at most, and a QR code to the original. Nothing is claimed that isn't in the source.
- The one complete story each issue must be out of copyright.
- Australian spelling. Nothing personal goes in this folder, because the repository is public.

Fonts (Young Serif, Newsreader, Familjen Grotesk) are under the SIL Open Font License.
