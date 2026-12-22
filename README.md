# Lankaners website (draft)

Temporary home for the Lankaners (96 Red Lion Road, Tolworth) website draft. It will move to the restaurant's own GitHub account and domain.

- `docs/` is the website (served by GitHub Pages).
- `menu.json` holds every dish and price, transcribed from the menu boards. Edit it, then run `python3 build.py` to rewrite `docs/index.html`.
- The page has a `noindex` tag while it's a draft. Remove it when it goes live on the real domain.
