# Submission copy (paste into the haX.baby dashboard)

**Project name:** LOSTOS: every wrong URL is a world

**Live URL:** https://visheshpandey.github.io/lost-sector-404/

**Broken link:** https://visheshpandey.github.io/lost-sector-404/this-page-does-not-exist

**Repo:** https://github.com/visheshpandey/lost-sector-404

## Project story
A 404 is the one page every site has and nobody designs, so I made the 404 the whole site. LOSTOS is an old-computer OS that boots a new lost sector from whatever you typed. `/abuot`, `/pricing-old` and `/asdf` each become a different place, with their own name, phosphor colour, ASCII landscape, resident (a moth that ate a stack trace, a retired screensaver, a semicolon that ran away) and a lost file buried in static. Tune the signal dial to recover the file. Collect fragments from three different sectors to assemble the root key and unlock a secret.

It stays helpful first. The page says in plain words that the page doesn't exist and shows the path you typed. Home and Back are always in the top bar, and Back works from a fresh tab. Near-miss typos get a "did you mean" link to the real page, and the built-in terminal understands `home`, `back` and `ls`.

How it's built: one self-contained `404.html` with no framework and zero network requests, on GitHub Pages, so every missing path at any depth returns a real HTTP 404 (checked with `curl -I` and DevTools). The path is hashed into a seed for a tiny PRNG that drives all the generation, so the same wrong URL always gives the same world. It starts silent with a visible sound toggle (Web Audio, no files) and supports reduced motion, 360px screens, and keyboard-only use.

## AI disclosure
Claude (Anthropic) was used to design and write the code (404 page, home and about pages, local test server), the page copy, and the README and write-up, working from the released brief. I picked the direction, deployed it, and tested it. No other AI tools were used.
*(Vishu: edit this to match exactly what you did. Gate 04 checks honesty.)*

## Asset credits
None. No external libraries, fonts, images or audio. ASCII art and sound (Web Audio synthesis) are original.

## Pre-submit checklist
- [ ] Live home loads
- [ ] `curl -I` on `/lost-sector-404/xyz` and `/lost-sector-404/a/b/c` returns 404 on the live host
- [ ] DevTools → Network → Doc shows 404
- [ ] Open a broken link in a fresh tab and click Back: it lands on home
- [ ] Repo is public
- [ ] Submit between 30 Nov 05:17 and 17:17 IST
- [ ] Optional: record 60s (wrong URL → tune → recover → "Get lost again" ×2 → secret)
