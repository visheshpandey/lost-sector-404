# LOSTOS: every wrong URL is a world (haX.baby 404 Hackathon)

**World: Old Computer.** Type any address that doesn't exist and LOSTOS boots a *lost sector* generated from your typo. Each sector has its own name, phosphor colour, ASCII landscape, resident, weather and hidden file. No two wrong URLs look the same.

- **Live:** https://visheshpandey.github.io/lost-sector-404/
- **Broken link:** https://visheshpandey.github.io/lost-sector-404/this-page-does-not-exist
- **Nested:** https://visheshpandey.github.io/lost-sector-404/deep/nested/missing/route
- **Typo (shows "did you mean"):** https://visheshpandey.github.io/lost-sector-404/abuot

## How it works

1. The missing path is hashed (FNV-1a) into a seed for a small PRNG (mulberry32).
2. The seed picks the sector name, palette, resident, lost file, weather and a structure, then generates terrain, stars and a moon sized to the screen.
3. **Hidden interaction:** the scene is buried in static. Slide the *signal tuner* (a native range input, so it works by keyboard) until it locks on the seeded frequency, which reveals the file.
4. **Secret:** recover fragments from 3 different sectors (stored only in your browser's localStorage) to assemble the ROOT KEY. The page turns gold and `sudo home` unlocks a VIP exit.
5. **Terminal:** `help`, `home`, `back`, `ls`, `goto <page>`, `lost`, `tune`, `sound`, `whoami`, `clear`. Mistyped commands get their own "did you mean".

## Brief compliance

| Requirement | How |
|---|---|
| True HTTP 404 | Static `404.html` on GitHub Pages. Every missing path, shallow or nested, gets document status 404. No SPA, no redirect. |
| One world | Old Computer: CRT glow, scanlines, boot log, terminal, ASCII art. The lost destinations are original and procedurally generated. |
| Hidden interaction | Signal tuner plus a 3-fragment secret. Starts silent with a visible **Sound: off/on** toggle. Reduced motion turns off flicker, boot typing and live static. |
| Escape route | A plain-language explanation comes first. **Home** and **Back** sit in the top bar on every load (Back falls back to Home in a fresh tab). There's also a "did you mean" link and the terminal `home` command. None of these need the game. |
| A11y and perf | Tested at 360px with no horizontal scroll and keyboard-only (skip link, then Home, Back, Sound). Visible focus, 44px targets, ASCII art is `aria-hidden` with a text description, live regions for signal and terminal. One HTML file, about 25 KB, zero network requests. |

## Files

- `404.html`: the entry (self-contained: inline CSS and JS)
- `index.html`: home page with sample wrong turns
- `about/index.html`: about and credits
- `tools/serve.py`: local server that mimics GitHub Pages' 404 behaviour
- `.nojekyll`

## Run locally

```bash
python3 tools/serve.py 8404
# open http://127.0.0.1:8404/lost-sector-404/
curl -I http://127.0.0.1:8404/lost-sector-404/this-page-does-not-exist      # HTTP/1.0 404
curl -I http://127.0.0.1:8404/lost-sector-404/deep/nested/missing/route     # HTTP/1.0 404
```

## Deploy (GitHub Pages)

1. Create a **public** repo named `lost-sector-404` and push these files to `main`.
2. Settings → Pages → Deploy from a branch → `main` / `(root)`.
3. Check: `curl -I https://visheshpandey.github.io/lost-sector-404/x/y/z` must return `404`.

The pages also work at a domain root (they detect the base path). For a different repo name, change `BASE` in `404.html` and the links in `index.html`.

## Credits

No external libraries, fonts, images or audio. Sound is synthesised with the Web Audio API. ASCII art is original. AI disclosure: see `SUBMISSION.md`.
