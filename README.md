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
