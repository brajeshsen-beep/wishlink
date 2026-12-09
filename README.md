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
2. `books.html` — Brajesh's bookshelf, 85 books taken from https://brajeshsen.com/bookshelf (1 reading, 48 to read, 36 read). Built by build.py from `books.json` + `books.template.html` (don't edit books.html by hand). Covers in `img/books/<slug>.webp`. Grid: every book tile is the same size (2:3); the cover fills the tile, title + author sit on the lower part of the cover over a dark fade, and the tag sits in the top-right corner. Lavender "To read" / "Read" header tiles (fanned covers) and "shelf note" tiles keep the canvas look of Brajesh's Duomo reference. No "Reading now" section: the book being read sits first under To read with an orange "Reading now" tag. Tags: Read (lavender, tick), To read (white, bookmark). Covers that were photos of a book on a background were cropped to the book (101 Essays, 11 Rules, Big Book of Small Ideas, Digital Minimalism, Power of Your Subconscious Mind, Surrounded by Idiots, Unseen, Writing Without Bullshit) — crop any new mockup cover the same way. Top: looping 3D cover-flow carousel (from his cosmos.so reference) with a tick scrubber; swipe, tap a side book to bring it forward, tap the centre book to jump to its tile. Filter pills: All / To read / Read. No reflections or backdrop blur (they made the carousel lag on iPhone).
Every sub-page needs a way back to `./`, because the home-screen web app has no browser back button. To add another page: create the HTML file and add an `<a>` row to `.rnd` in template.html, then run `python build.py`.
