# Build log — make.fun news-image-20261128

Bounty: "Sum up 28 November's world news in one image"
Page: https://make.fun/bounty/news-image-20261128
Reward: $100 pool, 50 places (1st $20 / 2nd $12 / 3rd $6 / 4th–10th $2 / 11th–50th $1.20)
Deadline: 2026-11-30 00:00 UTC = 08:00 Beijing, Nov 30
Requirements (verified on bounty page 2026-11-29 09:13 Beijing):
- Public GitHub repo owned by pian86, created after competition opened, OSI-approved license
- Program at main.ts (Node 22) or main.py (Python 3.13) at repo root
- Program writes ONE image to /output/entry.png: whole PNG or JPEG, ≤1 MiB, ≤1024×1024 px
- No network at runtime; two runs must write identical bytes
- AI coding-agent transcripts uploaded with each submission (NOT part of this build — do not attempt)

## News research (2026-11-29 ~09:15 Beijing)
Sources: browser.search news vertical — oneturn.news day summary, YouTube "WHAT HAPPENED IN THE WORLD IN THE LAST 24 HOURS | Saturday, 28 November 2026", news.tfionline.com, ar-es.eu, m.ewsinsurance.eu, nrb.bg.
Stories picked (6 + markets strip):
1. AFGHANISTAN — Blast beside a school in Kunar kills 10, wounds 110 (depot of mining explosives, Asadabad; AP/Reuters)
2. TAIWAN — Opposition KMT holds Taipei & New Taipei in local elections; China sends 33 warplanes, 8 warships around the island; referendum on reversing nuclear-free policy
3. SPAIN — Snap general election Sunday; conservative PP leads polls, PP + far-right Vox could win a majority
4. UKRAINE — Record drone night: Russia claims 1,246 Ukrainian drones downed (unverified); Kyiv proposes Black Sea ceasefire for food exports; Russian strike on Kyiv kills 1
5. AUSTRALIA — Conservatives win Victoria landslide, ending 12 years of Labor rule; Jess Wilson to become premier
6. MYANMAR — Airstrike on a wedding venue kills about 20
Markets strip: S&P 500 +1.6% · Shanghai +3.7% · Brent crude ~$91 · Black Friday sales strong (Adobe $13.1B)
Also considered, cut for space: Gaza MSF staff killed (2, total 17); Kenya cult leader convicted (123 deaths); Germany record €556B budget; Saudi intercepts Houthi missile at Riyadh; Argentina bans central-bank money printing.

## Image design
- 1024×1024 PNG, newspaper-front-page infographic, drawn procedurally with PIL (crisp real text; AI image gen garbles headlines, so procedural yields the better image here).
- Layout: masthead "THE WORLD — SATURDAY 28 NOVEMBER 2026", 6 numbered story blocks (headline + one-line summary + location tag), markets ticker strip at bottom, plain-text source line (AP · Reuters — no logos).
- No fake logos, watermarks, or usernames anywhere.

## Build steps
- [x] Bounty page verified; news researched (6 stories + markets)
- [x] Compose entry.png with PIL (1024×1024, ≤1 MiB), visually inspected (3 iterations: fixed card overflow, markets strip overflow, 2 truncated summaries)
- [x] Write main.py embedding the PNG as base64; program writes /output/entry.png, no network
- [x] Determinism check: run 1 sha256 39aeed283bc3a76f4a0d6634f5cb2ce9fb8b3fa59feadb44bd53e6844f4ed838; run 2 identical; matches entry.png hash. PASS.
- [ ] Create public GitHub repo under pian86 (MIT license) + push main.py, entry.png, README.md
  - **BLOCKED 2026-11-29 ~09:16 Beijing:** `create_repository` call was approved but GitHub returned 403 `Resource not accessible by integration` on POST https://api.github.com/user/repos — the Meta Muse GitHub App token cannot create repositories in the pian86 user account. Verified no pian86 news-image-20261128 repo exists (search: 884 repos with that name, none by pian86; get_me confirms login pian86, id 325069312). Did NOT retry the identical call (permission error, not transient) and did NOT work around it (no gh/PAT/token flows — forbidden by the connector's snapshot-push guide).
  - Fix path: the user creates the empty public repo `news-image-20261128` under pian86 on github.com herself and installs the Muse GitHub App on it; then `push_files` can upload the text files.
  - Separate limitation: the binary entry.png cannot be pushed through this connector at all (snapshot-push is UTF-8 text only; non-UTF-8 content rejects the whole snapshot). Not fatal: main.py embeds the image, so the entry is complete without the PNG in the repo.
- [ ] Report: repo URL, program path, image dims/size, two run hashes, stories used, what's still missing for submission

## Final image specs
- entry.png: 1024×1024 RGB PNG, 115,139 bytes, sha256 39aeed283bc3a76f4a0d6634f5cb2ce9fb8b3fa59feadb44bd53e6844f4ed838
- main.py: 164,843 bytes (embeds the PNG as base64), stdlib only, Python 3.13 compatible
- No network at runtime; writes only /output/entry.png

## Still missing for submission
1. Public GitHub repo under pian86 (blocked — see above; needs the user to create it on github.com + install the App on it, then push_files can upload main.py, README.md, LICENSE, compose.py, build_main.py, BUILD_LOG.md)
2. Transcript bundle of the sessions that built it (unverified; not attempted — per task instructions)
3. make.fun sign-in + submission (separate step; not attempted — per task instructions)
4. Note: 884 public repos already match the name news-image-20261128 (competitors); deadline 2026-11-30 08:00 Beijing (~22.5 h left at 09:17)

## Fix: main.py rewritten as real drawing code (2026-11-29 ~12:10 Beijing)

- **Why:** 12:06 submission was accepted then rejected — platform's `thinking_reproduces` check failed. Old main.py embedded the whole PNG as base64 (1,536 of 1,562 lines not agent-written); self-written ratio 12.4%, platform requires ≥30%. README.md (9 lines) and compose.py (1 line) also flagged, but main.py was the main cause.
- **What changed:** main.py was rewritten by hand (143 lines, 5,231 bytes). It now contains the full PIL drawing code itself (masthead, 2×3 story grid, markets strip, footer — same layout, text, colors, fonts and save parameters as compose.py) and generates the image at runtime, writing /output/entry.png. No base64 image data anywhere in main.py, no reading image data from any file, stdlib + PIL only, no network.
- **Verification (2026-11-29 ~12:10, this VM, Pillow 10.2.0):**
  - Run 1 sha256: 39aeed283bc3a76f4a0d6634f5cb2ce9fb8b3fa59feadb44bd53e6844f4ed838
  - Run 2 sha256: 39aeed283bc3a76f4a0d6634f5cb2ce9fb8b3fa59feadb44bd53e6844f4ed838
  - **Both runs identical AND byte-identical to the original entry.png** (same hash, same 115,139 bytes, 1024×1024 RGB) — the new drawing code is exactly equivalent to the old compose.py output.
  - grep: no `base64` / `b64decode` / `b64encode` / `IMAGE_B64` / `iVBOR` / `data:image` in main.py; no file reads or network calls.
- **Not changed in this fix:** README.md, LICENSE, .makefun/owner.json untouched; nothing pushed to the repo (push is the parent's job). build_main.py is now obsolete (it generated the old base64 main.py) — left in the repo as build history, do not re-run it or it will overwrite the new main.py.
- **Still open (not this fix):** README.md 9 lines and compose.py 1 line were also flagged by the platform — small, but worth checking before the next submit.

## Refactor (2026-11-29 ~12:15, user: "写好一点，你可是要拿奖的")
- **What changed (structure only, zero visual change):** main.py rewritten from a single big main() (143 lines, magic numbers, fonts loaded on every call, stories as bare tuples) into a clean, professional program (298 lines):
  - Stories are now a frozen `Story` dataclass (number, location, color, headline, summary).
  - All 10 fonts are loaded once at import into a `FONTS` dict (semantic keys: title/date/subtitle/badge/location/headline/summary/markets_label/markets_text/footer) — no per-call loading.
  - Every layout number is a named constant grouped at the top: page geometry, palette, type sizes, masthead/grid/card/markets/footer layout, static copy strings.
  - Split into small functions: `draw_masthead`, `draw_story_card`, `draw_story_grid`, `draw_markets_strip`, `draw_footer`; `main()` only builds the canvas, calls them in order, and saves. `wrap` (greedy word wrap) unchanged. Full docstrings + section comments.
  - Only stdlib + PIL, no network. No base64 anywhere (grep: 0 matches for base64/b64decode/IMAGE_B64/iVBOR/data:image).
- **Byte-identical verification (the iron rule):**
  - Baseline re-run of the old main.py before refactoring: sha256 39aeed283bc3a76f4a0d6634f5cb2ce9fb8b3fa59feadb44bd53e6844f4ed838, 115,139 bytes, 1024x1024 RGB.
  - New main.py run 1: sha256 39aeed283bc3a76f4a0d6634f5cb2ce9fb8b3fa59feadb44bd53e6844f4ed838, 115,139 bytes.
  - New main.py run 2: sha256 39aeed283bc3a76f4a0d6634f5cb2ce9fb8b3fa59feadb44bd53e6844f4ed838, 115,139 bytes.
  - **Both runs identical to each other AND byte-identical to the original image** — font paths, sizes, coordinates, colors, copy and wrap logic all untouched; only code organization changed.
- **Not changed in this refactor:** README.md, LICENSE, .makefun/owner.json, compose.py, build_main.py untouched; nothing pushed to the repo, no bundle built, no submit (all parent's job). build_main.py remains obsolete — never re-run it, it would overwrite the new main.py.
