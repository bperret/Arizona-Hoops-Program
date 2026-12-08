# Arizona Wildcat Hoops Gameday Program

A living gameday program for the 2026-27 Arizona men's basketball season. It is one self-contained page (`index.html`), hosted on Vercel from this repo and also published as a Claude artifact. A new edition comes out every Monday afternoon, after the AP and Coaches polls. It is the sister app of the [LSU Hoops program](https://github.com/bperret/lsu-hoops-program), and the scheduled tasks update both apps in the same run.

- **Cadence:** weekly, Mondays, plus a morning result patch on game days
- **Current version:** 1.4.1
- **Data as of:** Dec. 7, 2026 (8-2, AP No. 13, Coaches No. 12, next game vs. Tennessee Tech on Dec. 12). KenPom (No. 6), Torvik and win chances as of Dec. 3; not refreshed Dec. 7
- **Claude artifact:** slug `a9fc1a1d-e731-4612-807a-0da81f444a48`

## KenPom first

Arizona fans read KenPom, so the program leads with it. KenPom's own game predictions (FanMatch) are for subscribers, so the win chances and projected scores are **our estimate from KenPom's free home-page ratings**. `tools/kenpom_odds.py` does the math and explains the method. Torvik stays on the page as a second opinion: in each game's details, in the four-factors table, and for bracket odds (KenPom publishes no bracket odds).

## Pages

| Page | What it holds |
|---|---|
| Cover | Record, AP rank, KenPom rank, ticket stub for the next game, Road to Kansas City grid, weekly dose, poll ride |
| Schedule | Next-game card with countdown, This Week scouting, upcoming and results views, filters, KenPom-based win odds (Torvik in details), box scores, calendar links, fan picks |
| Roster | Player cards and sheets; coaching staff, support staff and leadership cards |
| Stats | Team vs opponents, KenPom table first, Torvik four factors, sortable player table |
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
| `G` | Every game. Finished games have `s`, `lsu` (Arizona's box row; the name is shared with the LSU app), `opp`, `top`, `rec`. Upcoming games have `t`, `tv`, `wp` and `pj` (KenPom-based), `tw` and `tpj` (Torvik), `even:1` when the KenPom projection is tied |
| `P`, `STAFF` | Players (per-game `st`) and staff cards |
| `TEAM`, `KP`, `TR` | Team per-game stats, KenPom, Torvik |
| `MAKE`, `ODDS`, `PROJ`, `TITLE` | Tournament odds, projected record, bracket projections, title odds |
| `RECRUITS`, `SCOUT` | 2027 signees; scouting report for each opponent in the coming week |
| `RAFTERS` | Honored jerseys (six) |
| `RUMORS` | Rumor Mill. The page shows the top 6 by heat, so keep at most 6. Real fan chatter only, with a link and a reality check. Never crimes, personal conduct, health or family claims. Never invent a take |
| `SAGA`, `LORE`, `ERAS`, `TERMS` | Legend of Bear Down, lore list, records, glossary |
| `LOG`, `SRCS` | Changelog and source dates on the About page |

Box rows are FG, FGA, 3P, 3PA, FT, FTA, ORB, TRB, AST, STL, BLK, TOV, PF. Record, projected finish, next game, countdown and the status strip all come from `G`. Do not hard-code them.

## Monday edition checklist (about 30 minutes)

Set `EDITION` first. Breaking news midweek waits for Monday unless it changes the schedule.

1. In `G`, add `s`, `lsu`, `opp`, `top` and `rec` to each finished game. Delete its `wp`, `pj`, `tw`, `tpj`. Source: Sports-Reference (`/cbb/schools/arizona/men/2027-gamelogs.html`).
2. Update `RANK` and add a `POLLS` row after the Monday AP poll.
3. Refresh `P[].st` and `TEAM` from Sports-Reference.
4. **KenPom first.** Read the KenPom home page (free; open it in Chrome). Update `KP`, then update `RATINGS` and the averages in `tools/kenpom_odds.py`, run it, and paste `wp`/`pj` into `G`. Update the cover, stats and March odds lines that quote KenPom.
5. Torvik (`barttorvik.com/team.php?team=Arizona&year=2027`, needs Chrome): update `TR`, `MAKE`, `tw`/`tpj`, and the bracket line in `PROJ`.
6. `NEWS`: 4 to 6 headlines. `SCOUT`: every opponent in the coming week, sourced numbers only.
7. Rumor Mill and fan pulse (see fan sources below). Godfrey case: check for a ruling.
8. `ODDS`, `PROJ`, `TITLE`. Add NET when the NCAA publishes it.
9. Bump `VERSION`, add a `LOG` entry, update `SRCS` dates, and add a line to `CHANGELOG.md`.
10. Syntax check, phone and desktop screenshots, push, republish the artifact.

## Fan sources

- **Bear Down Wildcats** (`beardownwildcats.com`, use the `www.` host): free, independent phpBB board. Basketball forum `f=8`, game threads `f=31`. Key threads: 2026-27 season `t=8545`, Caleb Holt `t=8647`, Tommy Lloyd `t=6603`, Krivas `t=8513`, Ivan `t=8507`. Read it in Chrome; WebFetch fails on it.
- **Wildcat Authority on On3** (Jason Scheer, Mike Luke): moved from 247Sports in October 2026. Board at `on3.com/boards/forums/arizona-basketball-forum.1257/`. Thread titles are free; posts are premium. Titles alone show the mood.
- **GOAZCATS** (Rivals): premium board; titles readable.
- **Arizona Desert Swarm**: open game threads. Its robots rules block Claude's fetcher, so cite it only from search results.
- **X:** @AZBandCatSports for athletic department chatter. X search does not load in the automation browser; use posts quoted in news or pasted by Benton.
- **Podcasts and newsletters:** Locked On Wildcats (Mike Luke), The Wildcat Scoop (Jason Scheer), the Daily Wildcat newsletter, the free Wildcat Authority newsletter.
- **Reddit (r/UofArizona, r/CollegeBasketball):** blocked for Claude's web tools. Use only posts or screenshots Benton pastes in; never work around the block.

## News and stats sources

Sports-Reference, KenPom, Bart Torvik, Arizona Athletics, Arizona Daily Star (Bruce Pascoe), AllSportsTucson, Arizona Sports, Arizona Wildcats On SI, Daily Wildcat, ESPN, CBS Sports, AP, VegasInsider, University of Arizona.

## Accuracy rules

- Every number comes from a named source with the date checked (`SRCS`).
- Win chances are labeled as our KenPom-based estimate, never as KenPom's own prediction.
- Known traps already fixed: the official fight song is "Fight! Wildcats! Fight!" (1929); "Bear Down, Arizona!" (Jack Lee, 1952) is the famous song. Bear Down Gym was dedicated Jan. 21, 1927. Arizona honors jerseys, not numbers; six men's jerseys hang, and only Elliott's 32 has not been worn since 1989. The Territorial Cup is a football trophy. ALKEME is the "largest publicly known" Big 12 arena naming deal.

## Design

Navy `#0C234B`, red `#AB0520`, sky `#81D3EB`, bloom red `#EF4056` for the brand. Graduate for numbers, Big Shoulders Display for headlines, Source Sans 3 for body text, Rye on the legend page. Wildcat paws and claw marks; the light-blue saguaros stay only on the cover. Centered layout, Title Case titles (applied by script, so write data in sentence case). Theme setting saved as `zona-theme`; fan picks as `zonaPicks`.

## Scheduled updates

The two scheduled tasks that maintain the LSU program now update both apps in one run:

- **Daily result patch** (6:47 a.m. Central, every day but Monday): adds any finished game's score and a one-line recap.
- **Monday edition** (2:39 p.m. Central): the full checklist above.

Each run pushes to GitHub (Vercel deploys from `main`) and republishes the Claude artifact.

See `CHANGELOG.md` for version history.
