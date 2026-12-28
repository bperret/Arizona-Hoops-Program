# Arizona Wildcat Hoops Gameday Program

A living gameday program for the 2026-27 Arizona men's basketball season. It is one self-contained page (`index.html`), hosted on Vercel from this repo and also published as a Claude artifact. A new edition comes out every Monday afternoon, after the AP and Coaches polls.

- **Cadence:** weekly, Mondays, when Benton asks for it in a chat
- **Current version:** 2.3.1
- **Data as of:** Dec. 28, 2026 (11-2, AP No. 11 from Dec. 21, Coaches No. 10 from Dec. 28, NET No. 6, Torvik No. 5; next game vs. Incarnate Word at McKale on Dec. 28)
- **Claude artifact:** slug `a9fc1a1d-e731-4612-807a-0da81f444a48`

## At A Glance

| Item | Detail |
|---|---|
| App | Live site: https://arizona-hoops-program.vercel.app. Claude artifact: https://claude.ai/artifact/MzSrcR8rY13wZZX7suZi7h |
| Status | Seasonal (2026-27 season) |
| Users and access | Live site public; Claude artifact owner only. Benton edits. |
| Hosting | GitHub (`main`) deployed by Vercel, plus the Claude artifact |
| Code | `index.html` (the whole site); `tools/` for checks, odds and team averages |
| Data | Plain constants at the top of the script in `index.html` (see Where the data lives) |
| Automation | None since Dec. 12, 2026. Benton asks for the Monday edition in a chat and Claude follows [MONDAY.md](MONDAY.md) |
| Changelog | `CHANGELOG.md`, plus the page's `LOG` constant |
| Version | In the bullet list above (each edition updates it) |
| Related docs | [MONDAY.md](MONDAY.md), [App Documentation Standard](https://claude.ai/artifact/UFpn4v3AfbNLw3tGeZheRZ) |

## Making Changes

Follow the shared checklist in the [App Documentation Standard](https://claude.ai/artifact/UFpn4v3AfbNLw3tGeZheRZ). Specific to this app:

- Each edition updates the version and data-date bullets at the top of this README and `CHANGELOG.md`.
- Edit data, not styles, in routine updates. Never hard-code what is derived from `G`. Times in `G` are Tucson time.
- Run `node tools/check.js` and the Playwright check at 390 and 1280 wide before every push.

### App Checks

How to work on any app is in the App Roster's [Working Rules](https://claude.ai/artifact/MoJ2Mh1nVe2FQgY1GtHzTu#sheet-sht_8mncjj2z5r.0). Unique to this app:

- **Run:** `npm install` once, then `node tools/check.js`. Vercel runs the same check before every deploy; a failure stops the deploy and the old version stays live. Then the Playwright check at 390 and 1280 wide, by hand.
- **Test as:** a first-time visitor on a phone, then at 1280 wide. There are no logins.
- **Broke before:** a Monday refresh changed the numbers but left the old writing (Dec 7).
- **Checked:** box scores add up, team averages, typed records, scouting for this week's games, missing scores, news order, copy repeated from the last edition, and that all 11 pages open without an error.
- **Not checked:** layout, player averages, and whether a rank, quote or rating is right or current. A game finished after the edition date only warns.

## Ratings: NET and Torvik

KenPom is no longer used: it blocks automated reads and its data is paid. The stats page leads with the NCAA NET (the committee's own ranking, with quadrant records) and Torvik's free ratings file. Win chances and projected scores are **our estimate from Torvik's ratings** (`tools/torvik_odds.py`), labeled that way on the page.

## Pages

| Page | What it holds |
|---|---|
| Cover | Record, AP rank, NET rank, ticket stub for the next game, Road to Kansas City grid, weekly dose, poll ride |
| Schedule | Next-game card with countdown, This Week scouting, upcoming and results views, filters, Torvik-based win odds, box scores, calendar links, fan picks |
| Roster | Player cards and sheets; coaching staff, support staff and leadership cards |
| Stats | Team vs opponents, NCAA NET table, Torvik ratings and four factors, sortable player table |
| March odds | Tournament odds, seed projections, title odds, how the 76-team field works |
| How we play | Half-court diagram and style notes |
| Bear Down 100 | The Legend of Bear Down (`SAGA`, `LORE`, `ERAS`) |
| Storylines | The RJ Godfrey case, how the roster came together, Rumor Mill |
| Future Wildcats | 2027 recruiting class |
| Tradition | Program history, Inside the Den (fan traditions and insider lore), Up in the Rafters, McKale |
| Fan guide | Season calendar, how to watch, where the fans talk, glossary |
| About (unlisted) | Changelog, checklist, sources. No menu link; opens only at `#desk-z7k2`. Not secure: the repo and page source are public. |

## Where the data lives

All content is in plain arrays at the top of the script in `index.html`. Times are Tucson time (MST, UTC-7, no daylight saving).

| Constant | Contents |
|---|---|
| `EDITION` | Weekly edition label, dates, results-through date, end of the coming week |
| `VERSION`, `RANK`, `POLLS` | Version, AP and Coaches rank, weekly AP rank history |
| `NEWS` | Weekly dose headlines, newest first |
| `G` | Every game. Finished games have `s`, `lsu` (Arizona's box row; the name is shared with the LSU app), `opp`, `top`, `rec`. Upcoming games have `t`, `tv`, `wp` and `pj` (Torvik-based), `even:1` when the projection is tied |
| `P`, `STAFF` | Players (per-game `st`) and staff cards |
| `TEAM`, `KP`, `TR` | Team per-game stats, NCAA NET (the `KP` name is kept), Torvik |
| `MAKE`, `ODDS`, `PROJ`, `TITLE` | Tournament odds, projected record, bracket projections, title odds |
| `RECRUITS`, `SCOUT` | 2027 signees; scouting report for each opponent in the coming week |
| `RAFTERS` | Honored jerseys (six) |
| `RUMORS` | Rumor Mill. The page shows the top 6 by heat, so keep at most 6. Real fan chatter only, with a link and a reality check. Never crimes, personal conduct, health or family claims. Never invent a take |
| `SAGA`, `LORE`, `ERAS`, `TERMS` | Legend of Bear Down, lore list, records, glossary |
| `LOG`, `SRCS` | Changelog and source dates on the About page |

Box rows are FG, FGA, 3P, 3PA, FT, FTA, ORB, TRB, AST, STL, BLK, TOV, PF. Record, projected finish, next game, countdown and the status strip all come from `G`. Do not hard-code them.

## Monday edition

Follow [MONDAY.md](MONDAY.md). It covers this app only, uses only sources a plain web fetch can read (no browser), and lists each source's freshness check. Every edition rewrites the cover, Storylines and Rumor Mill, not just the data. Godfrey case: check for a ruling every week.

Tools: `tools/check.js` (checks; `--save` once per edition), `tools/torvik_odds.py` (win chances), `tools/team_avg.js` (team averages from the box rows).

## Fan sources

- **Bear Down Wildcats** (`beardownwildcats.com`, use the `www.` host): free, independent phpBB board. Basketball forum `f=8`, game threads `f=31`. Key threads: 2026-27 season `t=8545`, Caleb Holt `t=8647`, Tommy Lloyd `t=6603`, Krivas `t=8513`, Ivan `t=8507`. Read it in Chrome; WebFetch fails on it.
- **Wildcat Authority on On3** (Jason Scheer, Mike Luke): moved from 247Sports in October 2026. Board at `on3.com/boards/forums/arizona-basketball-forum.1257/`. Thread titles are free; posts are premium. Titles alone show the mood.
- **GOAZCATS** (Rivals): premium board; titles readable.
- **Arizona Desert Swarm**: open game threads. Its robots rules block Claude's fetcher, so cite it only from search results.
- **X:** @AZBandCatSports for athletic department chatter. X search does not load in the automation browser; use posts quoted in news or pasted by Benton.
- **Podcasts and newsletters:** Locked On Wildcats (Mike Luke), The Wildcat Scoop (Jason Scheer), the Daily Wildcat newsletter, the free Wildcat Authority newsletter.
- **Reddit (r/UofArizona, r/CollegeBasketball):** blocked for Claude's web tools. Use only posts or screenshots Benton pastes in; never work around the block.

## News and stats sources

Sports-Reference, NCAA NET, Bart Torvik (ratings file), Arizona Athletics, Arizona Daily Star (Bruce Pascoe), AllSportsTucson, Arizona Sports, Arizona Wildcats On SI, Daily Wildcat, ESPN, CBS Sports, AP, VegasInsider, University of Arizona.

## Accuracy rules

- Every number comes from a named source with the date checked (`SRCS`).
- Win chances are labeled as our estimate from Torvik's ratings, never as Torvik's own prediction.
- Known traps already fixed: the official fight song is "Fight! Wildcats! Fight!" (1929); "Bear Down, Arizona!" (Jack Lee, 1952) is the famous song. Bear Down Gym was dedicated Jan. 21, 1927. Arizona honors jerseys, not numbers; six men's jerseys hang, and only Elliott's 32 has not been worn since 1989. The Territorial Cup is a football trophy. ALKEME is the "largest publicly known" Big 12 arena naming deal.

## Design

Navy `#0C234B`, red `#AB0520`, sky `#81D3EB`, bloom red `#EF4056` for the brand. Graduate for numbers, Big Shoulders Display for headlines, Source Sans 3 for body text, Rye on the legend page. Wildcat paws and claw marks; the light-blue saguaros stay only on the cover. Centered layout, Title Case titles (applied by script, so write data in sentence case). Theme setting saved as `zona-theme`; fan picks as `zonaPicks`.

## Updates

There are no scheduled tasks. Benton turned them off on Dec. 12, 2026 and asks for the Monday edition in a chat. Each edition pushes to GitHub (Vercel deploys from `main`) and republishes the Claude artifact.

See `CHANGELOG.md` for version history.
