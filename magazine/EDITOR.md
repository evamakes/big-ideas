# Editor's guide: making an issue

Each issue is about 32 portrait A4 pages: full articles, mostly light and fun with some deeper ones, meant to replace a week of scrolling.

1. **Set up.** `pip install segno pypdf ephem`. Node with Playwright and Chromium, and `pdftotext`, must be available. Copy the last issue's folder (`issues/01`) to the next number and rewrite it. Keep the class names and page structure.
   - **Cover dates run Saturday to Friday**, seven days, starting the Saturday it is delivered: issue 01 is 2–8 January 2027, issue 02 is 9–15 January 2027. The horoscope covers the same dates, so give `sky.py` that Saturday. Anything later is labelled "Coming up".
2. **Choose.** `python3 fetch.py 8` lists the week. Pick 6 or 7 complete articles, 1,000 to 3,000 words each, about two light for every deep one, from at least four publications. At least two from Substack. No two on the same subject. Avoid anything used in an earlier issue.
3. **Get the full text.** `python3 fulltext.py issues/NN name FEED "title words"`. Read the ends of each saved file in `issues/NN/private/` and delete sign-up lines and social links. Under 400 words usually means a paywalled post: choose something else, never summarise and call it complete. An article saved by the reader as a PDF works too: `python3 fulltext.py issues/NN name saved.pdf`.
4. **Never retype or reword an article.** `{{full:name}}` in `pages.html` drops the text in untouched. Use the real title, real author and publication date, and the publication's own subheading if there is one.
5. **One classic short story**, complete and out of copyright (author died before 1955), from Project Gutenberg, as `story.html`. Under 3,500 words.
6. **Write the small pages fresh**: hello, quiz or another silly page, the week briefly (four big stories, five nice ones, one page, sourced from the feeds), Virgo (`python3 sky.py YYYY-MM-DD` gives the real planet dates; the advice is for fun), your page, and something to do at the end of any article that finishes mid-page. Don't repeat last issue's jokes.
   - **The music page is in every issue**: three or four short music news items (at least one Australian), then five song picks. Each pick needs artist, title, one line on why it's worth a listen, who recommended it, and a QR code to a page you have opened and confirmed is that song. Mix new and old, at least one Australian. Never invent a song, a quote or a recommendation.
7. **Puzzles**: new words and clues in `issue.json`, with a new `seed`. Clues should point to this issue's articles.
   - **Every puzzle shows its difficulty**, set under `levels` in `issue.json` (1 Easy, 2 Medium, 3 Hard). The sudoku is generated to the level asked for, and the printed label is measured by solving it. Word search: 2 and 3 hide words backwards, so say so in the instructions. Crossword, judged honestly: 1 if nearly every answer is named in the issue, 2 if most are, 3 if most need outside knowledge or wordplay. Include at least one Easy and one Medium or Hard each week.
8. **Art**: redraw `art.py` for this issue. The cover picture must come from the lead article, and the cover line must be that article's real title. Change the colours from last time.
9. **Build**: `python3 build.py issues/NN`. Fix any overflow it names. If it says an ending sits alone, set a slightly smaller `--fs` on that section (not below 9.7pt). Aim for a multiple of 4 with no more than one notes page.
10. **Look at every page** as an image before sending. Check for overlaps, large gaps and missing text.

Voice: warm, dry, Australian spelling in our own words (articles keep their own). Every factual line must come from the source.

**This repository is public.** Never commit `private/`, PDFs or anything about the reader. Issues are personal copies for one reader and are not for sharing.
