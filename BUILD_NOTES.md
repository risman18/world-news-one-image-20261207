# BUILD NOTES — news-image-20261207

Competition: u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202
("Today's News in One Image: sum up Monday 7 December 2026 in a single
page"), make.fun. Pot $4, 10 places paid. Deadline 2026-12-07T16:15:00Z
(7 Dec 2026 23:15 WIB). Opened 2026-12-06T16:16:18Z; this session started
after opening. Blind rounds: no dev rank/score shows until results.

## Repo

- Repo: https://github.com/risman18/world-news-one-image-20261207
- Commit: first commit b161c15c7667fd1b2f110ef2ae6b5f7d4517d812 (the
  entry); a follow-up commit records the test evidence. Submit the
  repo's HEAD commit.
- Contents: `main.py`, `entry.png`, `render.py`, `README.md`, `LICENSE`
  (MIT, SPDX line), `.makefun/owner.json`, `BUILD_NOTES.md`

## Stories used (all facts read from sources on 6–7 Dec 2026; nothing invented)

1. **LEAD — Israel's midnight gamble.** Former general Gadi Eisenkot
   raced a midnight (11:59 p.m. local, Sunday) deadline to tell
   President Herzog he can form a government that would oust PM
   Benjamin Netanyahu, after the 27 Oct election produced no clear
   winner; he can seek a 14-day extension. Hours earlier, Israel said
   it killed Hamas military chief Nafez Sabih in an overnight Gaza City
   strike — the fifth Hamas military leader killed since October.
   Source: NBC News, 6 Dec 2026.
2. **Five tankers ablaze in Hormuz.** Iran's Revolutionary Guard said
   Saturday 5 Dec that five tankers caught fire after explosions in the
   eastern Strait of Hormuz. Claims unverified, no ships named; UKMTO
   reports three vessels struck in the area. Source: TBS News (Reuters),
   6 Dec 2026.
3. **Barrow wins third term.** Gambia's President Adama Barrow
   re-elected with 39.3% of the vote, ahead of Ousainou Darboe's 34.5%,
   in provisional IEC results from all 53 constituencies (vote 5 Dec,
   results announced 6 Dec). Source: Reuters, 6 Dec 2026.
4. **Verstappen steals the finale.** Max Verstappen passes Oscar
   Piastri on the penultimate lap to win the Abu Dhabi Grand Prix, the
   last race of the season; Kimi Antonelli takes the 2026 drivers'
   title. Source: Formula1.com, 6 Dec 2026.
5. **Bondi remembers in light.** A concert at Bondi Beach (6 Dec) and
   6,000 clay vessels glowing at Archer Park (4–14 Dec) mark a year
   since the attack that killed 15 people; the main anniversary is
   Monday 14 December. Source: NSW Government, Dec 2026.
6. **ALSO TODAY strip.**
   - US F-16 down near Hormuz on 4 Dec; cause disputed, under
     investigation (Al Jazeera, 5 Dec).
   - Le Pen meets Meloni in Rome today on political cooperation
     (7 Dec).
   - Luxon takes finance in a reshuffle; Black Ferns Sevens win
     41–10 in Cape Town (Newstalk ZB, 7 Dec).
   - The US Federal Reserve meets this week to set interest rates
     (Dec 2026).

## Build

- `render.py` written fresh in this session (Pillow + DejaVu fonts;
  cream/navy broadsheet, 1024x1024). The proven pre-rendered pattern
  from news-image-24 was followed (its BUILD_NOTES.md, render.py and
  main.py were read for process reference only); no file was copied and
  no other entrant's code or repo was read.
- `main.py`: Python 3 standard-library-only, copies shipped `entry.png`
  to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

## Verification

- `entry.png`: 1024x1024, RGB, 143,314 bytes (≤ 1,048,576).
- sha256: af7c0a05e1fb747032a620b17082d8d4b8cb9ea6cb162e414917af2ac05ae2a9
- `main.py` run twice with different `MAKEFUN_OUTPUT_DIR` values
  (/tmp/out1, /tmp/out2) and once with the default `/output` path:
  all three outputs byte-identical to each other and to `entry.png`
  (sha256 af7c0a05e1fb747032a620b17082d8d4b8cb9ea6cb162e414917af2ac05ae2a9,
  `cmp` clean).
- Image inspected visually at full size: masthead, dateline, lead
  story with clock panel, 2x2 grid, ALSO TODAY strip and footer are
  all legible, with no overlap or clipping. First render had the
  deadline panel caption overlapping "11:59" and grid source lines
  struck by the divider rule; fixed (panel re-laid out, bodies
  trimmed, grid re-spaced) and re-verified.
- Kit check (`node cli/makefun.mjs check --kit <kit> --repo .`, run
  2026-12-06T20:03Z, no transcripts yet): 4 passed — competition_open,
  snapshot (7 files, 162,754 bytes), license_osi (SPDX MIT), entrypoint
  (main.py, python3.13); 1 failed — transcripts_present (expected:
  the parent bundles after this session); 14 skipped; 5 checked at
  submission (repo_public, repo_owner via .makefun/owner.json,
  repo_created_after_open, commit_in_repo, duplicate_snapshot).
  Re-run check with the bundle before submitting.
- GitHub About set: homepage https://make.fun, topic `makefun`;
  repo public; all 3 README badges return HTTP 200.
