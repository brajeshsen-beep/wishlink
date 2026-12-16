# wishlink by Brajesh

Things I want, eventually. A running list with a ₹ counter of what it takes to own it all.

**Live:** https://brajeshsen-beep.github.io/wishlink/

## How it's updated
Products are added by sending Claude a product link or an image in the *Wishlist* project.
Claude fetches the details, photos and Indian price, then:

1. adds the product to `data.json` (newest first; `"owned": true` puts it under **Own**)
2. saves cut-out and photo images to `img/` as `<id>_hero.webp`, `<id>_orig.webp`, `<id>_g*.webp`
3. runs `python build.py` to regenerate `index.html`
4. commits and pushes. GitHub Pages republishes within a minute.

`tools/process.py` makes consistent cut-out images (flood-fill on plain backgrounds; `rembg` for busy ones).

## Data fields
`id, added, name, brand, cat, sub, price (INR), orig (source price if converted), india ("in" | "import"),
indiaNote, desc, why, links[{store, note, url}], hero, shots[[key, kind]], stock (false = sold out), owned`
Prices for imports are converted at the `fx` rates in `data.json`, before shipping and customs.

## Experiences
Places, trips and firsts, kept in `experiences` in `data.json` and shown under the **Experiences** tab
(nav order: Category · Product · Experiences · Own). The landing page is a scrapbook with no ₹ total at the top:
a "top of the list" polaroid (newest to-do), a "someday soon" checklist, a board of taped polaroids that flip over
for the why, season and budget, a torn-paper banner for the dream one (the priciest to-do), an "already lived"
board with LIVED stamps (hidden while nothing is done), and a film-strip mood board.

Fields: `id, added, name, where, type, why, photos[2 keys in img/], price (optional, rough INR estimate; shown on
the card only when set), when (optional), desc (optional), links[{store, note, url}] (optional), done (true = lived)`.
Photos are saved as `img/x_<key>_1.webp`, `_2.webp`. All 21 current entries are still to do; the "already lived"
section appears once any entry has `done: true`. The mood board rolls on its own (press to pause).

## Made memories
Brajesh's own photos, in `memories` in `data.json`: `img` (key in img/, saved as `m_NN.webp`), `caption` (short, handwritten on the frame), `ratio` (width/height, frame shape), `added`. Shown in the film strip at the bottom of Experiences, newest first; it drifts on its own and can be swiped by hand.

## Random stuff (added 9 Dec 2026)
A "random stuff" list sits in the footer of the Category tab, under the "wishlink." wordmark (hidden on the other tabs). Each row is a number, a name and a thin arrow, and opens a separate page in the repo root:
1. `home-workout.html` — Brajesh's 3-month home workout & diet plan (his own file, plus a "← wishlink" button in the header)
2. `books.html` — Brajesh's bookshelf, 82 books taken from https://brajeshsen.com/bookshelf (1 reading, 45 to read, 36 read; Brajesh removed 1000+ Little Habits, 101 Essays and A Big Book of Small Ideas — don't add them back). Built by build.py from `books.json` + `books.template.html` (don't edit books.html by hand). Covers in `img/books/<slug>.webp`. Grid (Brajesh's pick, 9 Dec): every book uses the same tile — genre label, big white title, author and tag at the top-left, with a large tilted cover (62cqw × 93cqw, same size for every book) coming in from the bottom-right corner. Tiles are 5:7 with 2px light dividers. Tile colours cycle through 5 clearly different shades (periwinkle, plum, steel teal, rose, deep indigo) so neighbours never look alike; header ("To read" / "Read") and filler tiles use the same cycle. Fillers (after every 6th book, in every filter): short quotes from books on the shelf (each under 15 words, one per book, with book · author) mixed with a few "shelf note" lines; no icons on them. Tags: Read = lavender with tick, To read = white with bookmark. Genres (`g` in books.json) were assigned by Claude, not taken from brajeshsen.com. Brajesh tried full-bleed covers with text on top (9 Dec) and didn't like it — don't go back to that. No "Reading now" section: the book being read sits first under To read with an orange "Reading now" tag. Covers that were photos of a book on a background were cropped to the book (101 Essays, 11 Rules, Big Book of Small Ideas, Digital Minimalism, Power of Your Subconscious Mind, Surrounded by Idiots, Unseen, Writing Without Bullshit) — crop any new mockup cover the same way. Top: looping 3D cover-flow carousel (from his cosmos.so reference) with a tick scrubber; swipe, tap a side book to bring it forward, tap the centre book to jump to its tile. Filter pills: All / To read / Read. No reflections or backdrop blur (they made the carousel lag on iPhone).
3. `reading.html` — "worth a read", Brajesh's reading list. Built by build.py from `reading.json` + `reading.template.html`.
4. `words.html` — **new words** (10 Dec 2026; row "new words"). "said, better": one word card at a time on a small stacked deck. "next word" (or swiping the card sideways) throws the card off and deals a new unseen word, letters dropping in. Each card: theme chip, level, pronunciation, part of speech, meaning, example sentence (word highlighted), "say it instead of", "hear it" (browser speech). "Keep it" saves words to a "words I kept" list. Level filter: all / beginner / intermediate / advanced. Progress (explored, kept, level) is saved in the browser (localStorage). Data: `words-data.js` → `window.WORDS`, rows `[theme 0-7, level 1-3, word, pronunciation, part of speech, meaning, example with *word* marked, say it instead of]`. 304 words (105 / 98 / 101). Examples are written fresh by Claude. To add words, append rows and bump the `?v=` on the script tag. The first version had a spinning theme wheel ("word roulette"); Brajesh found it not useful and asked for a simple next-word flow instead (10 Dec), so don't bring the wheel back.
5. `puzzles.html` — **puzzle box** (10 Dec 2026). "thought, through": one card at a time with a thinking timer, an optional hint, "reveal answer" (card flips), then Brajesh marks "got it" / "not this time". Score (warm-up 1, tricky 2, brain-bender 3 points; 1 less with a hint), streak with a flame, solved count. Missed puzzles come back later; skipped ones go to the end. Levels: all / warm-up / tricky / brain-bender. Data: `puzzles-data.js` → `window.PUZZLES`, rows `[level, type, puzzle, hint, answer, why]`; 129 hand-written (40 warm-up, 44 tricky, 45 brain-bender; types logic, lateral, numbers, patterns, chance). Progress is keyed by a hash of the puzzle text, so rewording a puzzle resets it. **Endless mode:** every 5th card, and every card once a level's hand-written puzzles are solved, is generated in the page (sequences, ages, work rates, percentages), so it never runs out. The flip is done in two JS halves (not `backface-visibility`), because WebKit showed the back face mirrored.
6. `proxy.html` — **proxy** (16 Dec 2026). "scroll, later": a gate Brajesh sees before opening Instagram, X or LinkedIn. An iPhone Shortcuts automation ("Proxy Gate") opens `proxy.html?app=instagram|x|linkedin` when one of those apps opens, unless a pass from the last 10 minutes exists. The page deals one random task (never the same type twice in a row; one free swap per visit): **read** the gist of an article from `reading.json` (done unlocks after 40 s), **solve** a warm-up or tricky puzzle from `puzzles-data.js` (reveal unlocks after 15 s), or **walk** 100 steps (counted with the phone's motion sensor; falls back to an 80 s timer if there is no sensor). When done, "back to <app>" runs the "Proxy Pass" shortcut (`shortcuts://run-shortcut?name=Proxy%20Pass&input=text&text=<app>`), which saves the time to `Shortcuts/proxy-pass.txt` in iCloud Drive and opens the app; "actually, I'll stay off" counts a win. Stats (swaps today, stayed off, day streak) live in the browser (localStorage `proxy.v1`). `?task=read|solve|walk` forces a task (for testing). Claude widgets can't read screen time or lock apps, so the lock is done by Shortcuts, not a widget.
Every sub-page needs a way back to `./`, because the home-screen web app has no browser back button. To add another page: create the HTML file and add an `<a>` row to `.rnd` in template.html, then run `python build.py`.

## Private hosting (Cloudflare Pages, 10 Dec 2026)
The site is moving from GitHub Pages (public) to Cloudflare Pages behind a password, so Brajesh can keep personal things here.
- `functions/_middleware.js` runs before every request. Without a valid sign-in cookie, pages show a wishlink-styled password screen (HTTP 401) and every other file (images, data.json…) returns 401. Only `/fonts/*` and the icons are open, so the sign-in screen can render.
- The password is the Cloudflare Pages secret `SITE_PASSWORD` (set by Brajesh in the dashboard; never in the repo). The cookie `wl_auth` is an HMAC of that password, HttpOnly + Secure, 180 days. Changing the password signs every device out. If the secret is missing the site stays locked (503).
- `/__logout` signs the current device out. Wrong passwords wait ~1 s before answering.
- Cloudflare Pages settings: no build command, output directory = repo root, production branch = main. Pushing `main` deploys; `gh-pages` is no longer needed once the move is done.
- After the move: make this repo private and turn off GitHub Pages, otherwise the old public copy stays online.
