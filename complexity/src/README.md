# Time Complexity course: sources

Thai theory course for a written DSA exam. The built pages are in `complexity/*.html`.

| Path | What it is |
|---|---|
| `md/<slug>.md` | One file per page (chapters 01–11, `index`, `summary`). Markdown plus `$math$`, `:::def/thm/proof/note/tip/warn/exam/ex` boxes and `:::q <1-3> title … :::sol … :::` practice problems. |
| `build.py` | Builds every page into `..`; KaTeX renders math at build time, so pages need no JavaScript for math. Chapter list and titles live in `CHAPTERS`. |
| `template.html`, `assets/` | Page shell, CSS, JS (theme, menu, open-all-solutions, "done" checkboxes). |
| `check/check.py` | Simulates every loop and recurrence in the course and compares with the stated counts and closed forms (112 checks). |
| `checkall.js`, `shot.js` | Playwright: every page at 1280 px and 390 px (console errors, KaTeX errors, overflow, links, solutions button); screenshots. |

```bash
cd complexity/src
npm i                      # katex
python3 build.py           # needs: pip install markdown pygments
python3 check/check.py     # numbers in the text
node checkall.js           # pages (needs playwright)
```
