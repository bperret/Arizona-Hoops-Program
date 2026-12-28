# Monday Edition: Arizona

Benton types "Monday" in a chat with this repo attached. That is the whole trigger. There are no scheduled tasks. This checklist covers Arizona only; LSU has its own.

Everything below works with a plain web fetch. No Chrome, no logins. KenPom is not used (it blocks automated reads and its data is paid); NCAA NET and Torvik's free ratings file replace it.

A Monday edition is a new week's program, not a data patch. The data steps take about a third of the run. The writing pass is required.

## The Cache Rule

The fetch tool often returns a stored copy instead of the live page (we have seen copies weeks old). So:

1. Add a cache-busting parameter with today's date to every data URL: `?v=YYYYMMDD`, or `&v=YYYYMMDD` if the URL already has a `?`.
2. Check the freshness marker in the table below before using any number.
3. If the marker is old, retry once with `v=YYYYMMDDb`, then use the backup source. Never use a number that fails its marker; mark it dated on the page instead.

## Sources

| Need | Fetch this | Freshness marker | Backup |
|---|---|---|---|
| Polls (AP) | `https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/rankings?v=DATE` | Poll week dated this Monday. The AP poll comes out around noon Central, so run the edition after that | AP poll story via web search |
| Polls (Coaches) | Same JSON, read on with offset 100000 if cut off | Same | Team site or news story via web search |
| Box scores | `https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/summary?event=EVENT_ID&v=DATE` | Final score present; team totals add up to the score | Sports-Reference game log (`/cbb/schools/arizona/men/2027-gamelogs.html`) |
| Event IDs | `https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/teams/12/schedule?v=DATE` (Arizona is 12). Long; read on with offset 100000 | Record matches | Search "espn gameId" plus matchup |
| Player season stats | Sports-Reference team page `/cbb/schools/arizona/men/2027.html?v=DATE` | Games played equals games on the schedule | `arizonawildcats.com/sports/mens-basketball/stats/2026-27` (official; AST, STL, BLK, TO are totals, divide by GP) |
| Team ratings | Torvik ratings CSV `https://barttorvik.com/2027_team_results.csv?v=DATE` | Records in the file match this week's records | None. Mark `TR` dated |
| NET | `https://www.ncaa.com/rankings/basketball-men/d1/ncaa-mens-basketball-net-rankings?v=DATE` | "Through Games" date is Saturday or Sunday | `https://superwestsports.com/basketball-rankings/` (rank and Quad 1). With `?v=` NCAA.com can come back empty; retry without it |
| Bracketology | Bracket Matrix `http://www.bracketmatrix.com/` (average seed, bracket count, each bracket's date) | Newest bracket dates are this week | Web search: ESPN, CBS, On3, Bleacher Report, FOX bracket stories |
| Tournament odds (`MAKE`) | `https://www.teamrankings.com/ncaa-tournament/bracketology/` | Arizona's record matches | Keep last week's with its date |
| Team stat ranks (`TR` rows 4 on) | `https://www.teamrankings.com/ncaa-basketball/team/arizona-wildcats/stats` | Points per game match `TEAM` | Mark dated |
| Title odds (`TITLE`) | `https://www.vegasinsider.com/college-basketball/odds/futures/` | Update date on the page. Refused automated reads on Dec. 28 | FOX Sports title odds story (DraftKings prices). If the two disagree on DraftKings, use FOX |
| Opponent scouting | Sports-Reference opponent page with `?v=DATE`; opponent athletics recaps; AP game stories via web search | Games played matches | ESPN game summary JSON for the opponent's last game |
| News | Web search: Arizona Sports, Arizona Desert Swarm, On3 article pages, AP | Dated this week | Skip the item |
| Fan chatter | Arizona Desert Swarm, the Bleacher Report Arizona page ("What's Buzzing" quotes X posts), AllSportsTucson | Post dates this week | Carry over at most two board cards with updated reality checks |

### Torvik CSV columns

1 rank, 2 team, 3 conf, 4 record, 5 adjoe, 6 oe rank, 7 adjde, 8 de rank, 9 barthag, 10 rank, 11 proj W, 12 proj L, 13 proj conf W, 14 proj conf L, 33 qual games, 42 WAB, 43 WAB rank, 45 adjt. Team names use Torvik's style: `Mississippi` for Ole Miss, `Iowa St.`, `Arizona St.`, `Washington St.` The file is about 207,000 characters, so it takes three reads (offsets 0, 100000, 200000).

### Do Not Use

- KenPom (blocks automated reads; paid).
- Torvik team pages and `trank.php` (browser check screen). Only the CSV works.
- ESPN team statistics pages and BPI (stale stored copies).
- Bear Down Wildcats and On3 boards (refuse fetches). Reddit (blocked; use posts only when Benton pastes them).

## Steps

### 1. Setup

Attach the repo with push access and clone it. Read the README. Set `EDITION` (label, date, next, nextLabel, thru, weekEnd = next Monday 00:00 MST).

### 2. Results

For every game since the last edition: ESPN summary JSON for the box rows (FG, FGA, 3P, 3PA, FT, FTA, ORB, TRB, AST, STL, BLK, TOV, PF), checked against the final score. Fill `s`, `lsu`, `opp`, `top`, `rec`. Delete `wp`, `pj` and any `note`. Recompute `TEAM` with `node tools/team_avg.js --write`.

### 3. Data

- `RANK` and a new `POLLS` row.
- NET: rank and quadrant records into the `KP` table (it is the NET table now) and the NET line in `PROJ`.
- Torvik CSV: `TR` T-Rank, adjusted offense and defense with ranks; quality games and WAB for the insight cards.
- `P[].st` from Sports-Reference (or the official Arizona stats page).

### 4. Win Chances

Update `tools/torvik_odds.py`: every remaining opponent's adjoe, adjde and adjt from the CSV, `AVG_O` and `AVG_T` (average of every team's adjoe and adjt; ask the fetch tool to list `rank,adjoe,adjt` for every row in each of the three chunks, then average in Python), and `GAMES` (remaining games, in order, with H, A or N). Run it and paste `wp` and `pj` into `G` (`even:1` when the projected score is tied). Update every hand-written line that quotes these numbers: cover, scouting cards, Road grid summary, March odds, hardest-stops callout.

### 5. Writing Pass (Required)

- Cover: new headline and deck for this week's story; rewrite all three cover cards.
- Storylines: lead with this week's biggest story; update the timeline; refresh the callout.
- Rumor Mill: six takes from this week's fan talk, each with a real link, heat 1 to 5 and a reality check. Never crimes, sexual misconduct, drug use, health or family claims. Never invent a take.
- `NEWS`: 4 to 6 dated items, newest first.
- `SCOUT`: every opponent before `weekEnd`, from the opponent's own sources.
- Player highlights (`P[].hl`, `watch`) from last week's games.
- What the Numbers Say cards, How We Play cards, the Legend's Now chapter.
- Bear Down voice. KenPom is not cited.

### 6. Stale Sweep

Search the page for last week's rank, record and dates, "this week," "Tuesday," and every number quoted in prose. Each one must match this week's data or carry its date. Fix the copy, not just the data constants.

### 7. Versions

Bump `VERSION` (minor), add a `LOG` entry, update `SRCS` dates, README "Current version" and "Data as of", and `CHANGELOG.md`.

### 8. Checks and Publish

- `npm install` once, then `node tools/check.js --save`. The `--save` stores this edition's copy fingerprint in `tools/editions.json`, so next week's check can spot repeated writing. Every check must pass. Vercel runs the same check and will not deploy a failure.
- Playwright at 390 and 1280 wide on every page: no page errors, no horizontal overflow; open one game sheet and one player sheet.
- Commit to `main` ("Edition: week of DATE"), push (Vercel deploys).
- Republish the Claude artifact with `get_artifact` then `publish_files` (mode `patch`): `a9fc1a1d-e731-4612-807a-0da81f444a48` (owner only).

### 9. Report

One short section: record and rank, what changed (data and copy), anything dated or unverified, and whether the push and the artifact publish each succeeded.
