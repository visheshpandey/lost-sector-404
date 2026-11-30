# LOSTOS · Dead Link Run (haX.baby 404 Hackathon)

**World: Old Computer.** Every broken link on this site becomes a playable level. The letters of the URL you typed are rendered in a neon pixel font, and they *are* the terrain. Run across them, grab data packets, stomp bugs, and reach the HOME portal, which takes you to the homepage.

- **Showcase video (full story, 78s):** https://drive.google.com/file/d/1scGjqU1Qo7Cf328V_1ZaxYConPYScHkl/view?usp=drivesdk
- **Live:** https://visheshpandey.github.io/lost-sector-404/
- **Broken link:** https://visheshpandey.github.io/lost-sector-404/this-page-does-not-exist
- **Nested:** https://visheshpandey.github.io/lost-sector-404/deep/nested/missing/route
- **Typo (shows "did you mean"):** https://visheshpandey.github.io/lost-sector-404/abuot

## What's in it

- **Story: the 404 virus.** A wrong URL infects the whole page: the heading glitches, a red vignette appears, and the tab title changes. A one-time red flash and a terminal log show the virus locking three pretend files (photos.zip, homework.docx, passwords.txt), then the virus types to you live. Recover each file with a quick win: beat the 404 Monster in Run, smash half your URL in Breakout, or fix 5 links in Typo. A story scene follows each win and the page heals a little. With 3/3, the final level, THE CORE, starts: shoot the dodging virus eye 3 times through glitch blocks that eat arrows. The twist: "404: the page you were looking for... was me." Press Restore, the page heals completely, and you open your unlocked files. It's clearly labelled as a game, and "Skip, take me home" plus the Home and Back buttons are always there.

- **Bow-and-arrow game picker:** every broken link opens on an archer standing on your URL's letters. Aim (mouse, drag, or arrow keys), shoot with gravity-arced arrows, and hit a target to choose **Run**, **Breakout**, **Typo** or the small moving **Chase** target. A bullseye gives you a gold character. Plain buttons underneath let anyone pick without aiming, and Enter or 1–4 work too.

- **Procedural levels from the URL.** The missing path is hashed (FNV-1a) into a PRNG seed (mulberry32). It sets the palette, sector name, pits, floating platforms, bugs, packet placement, the hidden golden byte, the background city, and a per-URL chiptune.
- **Your typo is the terrain.** Each character is drawn with a 3×5 pixel font at one tile per pixel. Letter tiles are holographic one-way platforms: you can jump up through them and land on top, and they crumble about half a second after you step on them, then regrow.
- **Game feel:** fixed 60 Hz timestep, coyote time, jump buffering, variable jump height, double jump, squash and stretch, after-image trail, chromatic split at speed, particles, screen shake, glitch respawn, checkpoints.
- **Rendering:** a 320×180 pixel buffer scaled crisp, with two-pass downsampled bloom, CRT scanlines and vignette, a power-on animation, parallax stars, a server-tower skyline with blinking windows, and binary rain.
- **Sound:** off by default with a visible toggle. Everything is synthesised with Web Audio: SFX and a seeded bass and lead loop.
- **Boss: the 404 Monster** guards the HOME portal in an arena at the end of every level. Stomp it 3 times (it hops, speeds up and flashes when hit) to unlock the portal. Home and Back stay in the top bar, so the boss never blocks leaving.
- **Chase mode:** a glitching "deletion wave" eats the level behind you, speeding up over time and stopping at the boss arena. It has its own best time and ghost.
- **Rewind:** hold Z (or the touch button) to rewind up to 5 seconds. It undoes falls and hits, rewinds the wave, and shows a VHS effect.
- **LOSTOS Arcade** (from the start and win screens), two more games made from your broken link:
  - **Link Breakout:** the bricks are the pixel letters of your URL. Keyboard, mouse or touch paddle, with a wide-paddle power-up and a ball that slowly speeds up.
  - **Typo Fixer:** broken links like `/hmoe` fall from the sky, and you type the real page name before they land. The first one is your own typo (e.g. `/abuot` → `about`). Combos multiply your score, and it works with the phone keyboard.
- **Ghost race:** your best run on each level is recorded and replays as a gold "BEST" ghost you race next time.
- **Build a level from any word:** type your name (or anything) and play it as a level instantly.
- **Victory postcard:** a downloadable PNG of your run with your time, packets and broken link.
- **Extras:** speedrun timer with per-level best (localStorage), "Copy challenge" link, "Get lost again" (random new level), pause, restart, checkpoints, and blinking invulnerability after respawn.

## Brief compliance

| Requirement | How |
|---|---|
| True HTTP 404 | Static `404.html` on GitHub Pages. Any missing path, shallow or nested, returns document status 404. No SPA catch-all, no redirect. |
| One world | Old Computer: CRT, phosphor palettes, boot-style overlay, pixel font, binary rain. The lost destination is an original, procedurally generated "sector". |
| Hidden interaction | The playable level and the hidden golden byte. Starts silent with a visible mute. With `prefers-reduced-motion`, shake, glitch, CRT flicker and the power-on animation are off and particles are reduced. Nothing autoplays: the game waits for PLAY. |
| Escape route | A plain-language explanation above the game. **Home** and **Back** stay in the top bar the whole time (Back falls back to Home in a fresh tab), plus a "did you mean" link. Pause and win screens also link home. None of this requires playing. |
| A11y and perf | Tested at 360px (touch pad appears, no horizontal scroll) and keyboard-only (Enter to play, arrows/WASD, Space, Esc pause with focus moved to Resume). Visible focus, 44px+ targets, a canvas text alternative, live-region announcements for packets, deaths and the win. One HTML file, zero network requests. |

## Files

- `404.html`: the entry (self-contained HTML, CSS and JS)
- `index.html`: home page with sample broken links
- `about/index.html`: about and credits
- `tools/serve.py`: local server that mimics GitHub Pages' 404 behaviour
- `.nojekyll`

## Run locally

```bash
python3 tools/serve.py 8404
# open http://127.0.0.1:8404/lost-sector-404/anything-you-like
curl -I http://127.0.0.1:8404/lost-sector-404/this-page-does-not-exist      # 404
curl -I http://127.0.0.1:8404/lost-sector-404/deep/nested/missing/route     # 404
```

Add `?debug` to a broken URL to expose `window.__dl` (state and level dump) for automated testing.

## Deploy (GitHub Pages)

1. Create a **public** repo named `lost-sector-404` and push these files to `main`.
2. Settings → Pages → Deploy from a branch → `main` / `(root)`.
3. Verify: `curl -I https://visheshpandey.github.io/lost-sector-404/x/y/z` must return `404`.

The pages detect their base path, so they also work at a domain root. For another repo name, change `BASE` in `404.html` and the links in `index.html`.

## Credits

No external libraries, fonts, images or audio. Pixel font, sprites and music are original and generated in code. AI disclosure: see `SUBMISSION.md`.
