# Changelog

## 2.3.1 (Dec. 28, 2026)

- Polls: Arizona stays No. 10 in the Dec. 28 Coaches poll. The AP released no poll on Dec. 28, so No. 11 from Dec. 21 stands and `POLLS` gets no new row. The Poll ride note says so; take that line out with the next AP poll.

## 2.3 (Dec. 28, 2026)

- Edition: week of Dec. 28, published Monday morning. No games since Dec. 21, so results, box rows and player averages stand.
- Polls not refreshed: the Dec. 28 AP and Coaches polls were not out. `RANK` and `POLLS` are still Dec. 21. Next step: add the `POLLS` row and update `RANK`.
- NET No. 6 (through Dec. 26; Quads 2 to 4 through Dec. 23). Torvik ratings from the Dec. 28 file, Division I averages held from Dec. 26 (no rating moved more than 0.05). Three projected scores moved a point.
- Bracket Matrix (Dec. 26) moves Arizona to the No. 1 seed line. CBS date is now Dec. 21.
- Godfrey: motion to reconsider (NCAA answer due noon Dec. 28) and the signing now tentatively Jan. 4.
- Scouting refreshed for Incarnate Word and Iowa State (Killyan Toure). New cover, storylines, Rumor Mill, news, player notes, insight and How We Play cards.
- Still dated: title odds (Dec. 21 to 25). VegasInsider now refuses automated reads.
- `MONDAY.md`: poll timing, a NET backup and the VegasInsider block.

## 2.2.1 (Dec. 26, 2026)

- Refreshed the parts 2.2 left dated: bracket projections, tournament odds, title odds and team stat ranks.
- New sources: Bracket Matrix (55 brackets), TeamRankings (bracket odds, team stats), FOX Sports (DraftKings title price). Torvik's team pages still refuse automated reads.
- TeamRankings counts turnovers per play and free throws per shot, so those rows do not compare directly with the old Torvik ones.
- `tools/torvik_odds.py`: Division I averages recomputed from the Dec. 26 file (offense 107.70, tempo 68.44; two teams' rows were cut at the read boundary). Offense had risen 0.59 since Dec. 7. Win chances and projected scores updated.
- `MONDAY.md`: the new sources added to the source table.

## 2.2 (Dec. 26, 2026)

- Edition: week of Dec. 21, published late. AP No. 11, Coaches No. 10, NET No. 6 (through Dec. 23).
- Arkansas W 81-72 and Northern Illinois W 91-60 with full box scores (ESPN, individual rebounds to match the earlier rows). Player averages from Arizona Athletics through Dec. 21.
- Torvik ratings, win chances and Wins Above Bubble from the Dec. 26 file. The Division I averages in `tools/torvik_odds.py` are still Dec. 7.
- Godfrey: the Dec. 18 ruling against him and the Dec. 22 NCAA memo.
- Scouting reports for Incarnate Word and Iowa State. `EDITION.weekEnd` is Jan. 4 so Iowa State shows in This Week.
- New cover, storylines, Rumor Mill, news, player notes, insight and How We Play cards.
- Fixed: Iowa State tip time (now 10 a.m. Tucson), seven TV listings, and long opponent names running into the stub on the cover ticket. The Wins Above Bubble box now reads from the data.
- Not refreshed: Torvik four factors and bracket odds (Dec. 3), bracket projections, title odds.

## Docs and checks (Dec. 20, 2026)

- New `tools/check.js`. Vercel runs it before every deploy and a failure stops the deploy (`vercel.json`). The page did not change.
- `MONDAY.md` now covers Arizona only. LSU steps and links removed.
- Known gap it warns about: the Dec. 19 Arkansas result is not in yet.

## Docs (Dec. 19, 2026)

- README: App Checks added under Making Changes. No page or data change.

## 2.1 (Dec. 14, 2026)

- Edition: week of Dec. 14. AP No. 11, Coaches No. 10, NET No. 8 (through Dec. 13).
- Tennessee Tech W 132-101 with the full box score (ESPN, individual rebounds to match the earlier rows). Player averages from Arizona Athletics through Dec. 12.
- Torvik ratings, win chances and Wins Above Bubble from the Dec. 14 file.
- Full Arkansas scouting report. New cover, storylines, Rumor Mill, news, player notes, insight and How We Play cards.
- Stats page boxes now read NET and T-Rank from the data; Wins Above Bubble replaces the Sports-Reference SRS box.
- Not refreshed: Torvik four factors and bracket odds (Dec. 3), bracket projections, most title odds. The fan boards could not be read, so one Rumor Mill card is carried over.

## 2.0 (Dec. 8, 2026)

- KenPom dropped. Win chances and projected scores now come from Torvik's ratings (`tools/torvik_odds.py`); `tw`/`tpj` removed. `tools/kenpom_odds.py` removed.
- Stats page leads with the NCAA NET (rank, quadrant records, Wins Above Bubble). Cover score box shows NET. Every KenPom line in the copy now cites NET or Torvik.
- New `MONDAY.md`: the browser-free Monday workflow. New `tools/team_avg.js`.

## 1.4 (Dec. 8, 2026)

- Torvik ratings from `https://barttorvik.com/2027_team_results.csv` (WebFetch reads it; no browser needed): `TR` efficiencies, quality games, Wins Above Bubble. New `tools/torvik_odds.py` recomputes `tw` and `tpj`.
- Insight cards rewritten (Real Schedule now 3-2 in quality games); 2-point % from box scores.
- Monday checklist: refresh `tools/torvik_odds.py` ratings from the CSV and paste `tw`/`tpj` into `G`. KenPom still needs a browser or an approved fetch.

## 1.3 (Dec. 8, 2026)

- Copy pass after St. John's: cover headline and cards, new Storylines lead (the Garden loss), timeline, `RUMORS`, `P[].hl` and `watch`, Ironmen and offense cards, `SAGA` Now chapter, `NEWS`.
- `P[].st` from Arizona Athletics season stats (10 games through Dec. 5).
- Every Monday edition rewrites the cover, Storylines and Rumor Mill, not just the data constants.

## 1.2 (Dec. 7, 2026)

- Monday edition: AP No. 13, Coaches No. 12; `POLLS` row; `NEWS`.
- St. John's box rows filled from Sports-Reference; its `note` removed. `TEAM` is now computed from all `G` box rows.
- `SCOUT`: Tennessee Tech kept, Arkansas added, St. John's removed. `EDITION.weekEnd` is Dec. 21 so Arkansas shows in This Week.
- `tools/kenpom_odds.py`: St. John's removed from `GAMES`.
- Run without a browser: KenPom, Torvik, `wp`/`pj`/`tw`/`tpj`, `MAKE`, `PROJ`, `TITLE`, `P[].st` and the Bear Down Wildcats board read were not refreshed. Refresh them first next Monday.

## 1.1.3 (Dec. 5, 2026)

- Result patch: St. John's L 62-64. Arizona is 8-2.
- Tennessee Tech scouting report added to This Week (Dec. 12, McKale).

## 1.1.2 (Dec. 5, 2026)

- Theme button: crisp sun, moon and half-circle icons replace the emoji, centered with the word and evenly spaced.
- Cover ticket: the venue word on the stub (McKALE, AWAY or NEUTRAL) now shrinks to fit the stub.

## 1.1.1 (Dec. 3, 2026)

- Copy pass: cover headline "The Encore: Year 100 of Bear Down", "How Good Are We?", "How We Play", tighter text on every page. KenPom added to Follow Along.

## 1.1 (Dec. 3, 2026)

- KenPom first. Game win chances and projected scores now come from KenPom ratings (our estimate; method in `tools/kenpom_odds.py`). Torvik is the second opinion in game details. Cover shows KenPom No. 6.
- "Wildcat Hoops" brand in one color, bloom red.
- Paw prints and claw marks replace most cactus art. The footer trail is paws; the legend sun has claw marks. The cover keeps its light-blue saguaros.
- New Inside the Den section on Tradition: the WC hand sign, the Zoo always stands, tees for threes, dirt sheets, Point Guard U, Rufus the $9.41 bobcat, Wilbur and Wilma, Tempe Normal, guarding A Mountain.
- Rumor Mill rebuilt from the Bear Down Wildcats board and On3 thread titles, each with a reality check.
- Fan guide: Where the Fans Talk, with the free Bear Down Wildcats board, On3, GOAZCATS, Desert Swarm, podcasts, X and newsletters. Wildcat Authority now listed on On3.
- News: Dec. 3 ESPN mock draft (Holt 3, Krivas 5, Kharchenkov 8); Nov. 30 ruling on the NCAA subpoena for AD Desireé Reed-Francois; Godfrey hearing Dec. 16.
- Accuracy fixes: official fight song is "Fight! Wildcats! Fight!"; Bear Down Gym dedicated 1927; six honored jerseys with correct years; Territorial Cup is football; naming deal wording; ESPN+ wording; Lloyd's Lute quote in the Final Four chapter.
- Favicons, home-screen icons and web manifest. README and changelog.

## 1.0 (Dec. 3, 2026)

- First edition, modeled on the LSU Hoops program: cover with Road to Kansas City and poll ride, schedule with St. John's scouting report, roster and staff cards, stats, March odds, How Arizona Plays, The Legend of Bear Down, storylines and Rumor Mill, Future Wildcats, Tradition, fan guide.
