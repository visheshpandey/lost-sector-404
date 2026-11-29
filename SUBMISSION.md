# Submission copy (paste into the haX.baby dashboard)

**Project name:** LOSTOS · Dead Link Run

**Live URL:** https://visheshpandey.github.io/lost-sector-404/

**Broken link:** https://visheshpandey.github.io/lost-sector-404/this-page-does-not-exist

**Repo:** https://github.com/visheshpandey/lost-sector-404

## Project story
Most 404 games drop a generic mini-game onto an error page. In Dead Link Run, the broken link itself is the game. Mistype any URL on the site and you land on an archer standing on the letters of your typo: shoot a target with the bow to pick your game. Then LOSTOS, an old-computer OS, builds a level out of the exact address you typed. Its letters become giant neon blocks you run across. They're holographic, so you can jump up through them, but they crumble under your feet. Grab the data packets, stomp the bugs, find the hidden golden byte, then beat the 404 Monster that guards the HOME portal, which takes you to the real homepage. Hold Z to rewind time when you mess up, or try Chase mode, where a deletion wave eats the level behind you. The LOSTOS Arcade adds two more games built from the same link: Link Breakout, where the bricks are your URL's letters, and Typo Fixer, where broken links fall from the sky, starting with your own, and you type the real page name to fix them. `/abuot`, `/pricing-old` and `/a/b/c` are completely different levels, each with its own colours, layout and chiptune. A speedrun timer, a ghost of your best run to race, a "build a level from any word" box, a downloadable victory postcard and a "copy challenge" link turn a dead end into something people share.

It stays helpful first. Above the game it says in plain words that the page doesn't exist and shows the path you typed. Home and Back are always in the top bar (Back works from a fresh tab), and near-miss typos get a "did you mean" link. Nobody has to play to leave.

How it's built: one self-contained `404.html` with no framework and zero network requests, served by GitHub Pages, so every missing path at any depth returns a real HTTP 404 (verified with `curl -I` and DevTools). The path is hashed into a seed for a small PRNG that drives level generation, palette and music. It runs on a canvas 2D engine at a fixed 60 Hz, with coyote time, jump buffering, double jump, one-way crumbling platforms, particles and glitch respawns, plus two-pass bloom, scanlines and parallax. Sound is synthesised with Web Audio and is off until you turn it on. It supports reduced motion, touch controls at 360px, and full keyboard play. I tested it with an automated bot that beat five different URL levels end to end.

## AI disclosure
Claude (Anthropic) was used to brainstorm the concept and to write the code (game engine, level generator, rendering, audio, home and about pages, local test server and bot tests), the page copy, and this README and write-up, working from the released brief. I chose the direction, reviewed and play-tested it, and deployed it. No other AI tools were used.
*(Vishu: edit this to match exactly what you did. Gate 04 checks honesty.)*

## Asset credits
None. No external libraries, fonts, images or audio. The pixel font, sprites and music are original and generated in code.

## Pre-submit checklist
- [ ] Live home loads
- [ ] `curl -I` on `/lost-sector-404/xyz` and `/lost-sector-404/a/b/c` returns 404 on the live host
- [ ] DevTools → Network → Doc shows 404
- [ ] Broken link in a fresh tab → Back → lands on home
- [ ] Play one level to the HOME portal on desktop and phone
- [ ] Repo is public
- [ ] Submit between 30 Nov 05:17 and 17:17 IST
- [ ] Optional 60s video: type a nonsense URL → play → crumble + stomp → portal → "Get lost again" → a totally different level
