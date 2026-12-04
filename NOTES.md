# NOTES — news-image-20261204 build (4 Dec 2026, session starting ~02:11 UTC)

## Competition
- Slug: news-image-20261204 — "Sum up 4 December's world news in one image"
- Prize $100 USDC, top 50 paid (1st $20). Entries close 6 Dec 2026 07:00 WIB.
- Harness program/v1; entrypoint main.py (stdlib only, NO repository
  imports); output /output/entry.png 1024x1024, max 1 MiB.
- Bundle (transcript) required; session started after competition opened
  4 Dec 00:00 UTC (this session began ~02:11 UTC).

## News verification (all stories first reported 3–4 Dec 2026)
- LEAD — Nvidia CEO grilled by Senate: verified against Reuters
  (Dec 4: 3+ hour hearing, lone witness, affair acknowledged <1 month
  ago, both parties, subpoena vote on Lutnick / Dec 17) AND BBC
  ("Jensen Huang says AI chips were smuggled into China in bruising
  Senate hearing"). REJECTED as lead: a "Trump orders Hormuz blockade"
  item — its Reuters source is dated 11 Apr 2026, not 4 Dec.
- Kyiv mall strike: Reuters + AP — 4 killed at Oasis mall, Obolon,
  Thu 3 Dec; third straight day of daytime strikes; 24 killed Wed.
- Oil/Hormuz: Reuters Dec 4 — Brent $93.00, down 2.51% Thu; Iran
  tanker attacks in Hormuz continue into December; Houthis hit Saudi
  energy sites.
- Trump 63 pardons: AP + USA Today + NY Post — signed Thu 3 Dec,
  reported 4 Dec 00:22 UTC; drug + Clean Air Act cases; second-term
  total now >220, most since Clinton.
- Duterte impeachment: Reuters — VP Sara Duterte takes the stand Fri
  4 Dec, denies unexplained-wealth claims.
- Sydney heatwave: Reuters Dec 4 — 39°C forecast, 40°C+ in western
  suburbs; total fire bans, Greater Sydney / Blue Mountains.
- India bills: Jagran Josh / Reuters — delimitation + women's
  reservation bills passed; MPs 543 to ~850; RBI decision due Fri.
- Briefs: rupiah record low 18,437 (Reuters Dec 4), Monash IVF breach
  (Reuters Dec 4), EU tighter Russian visas (Dec 3), Kim ends China
  state visit (Dec 3), billionaires near $20tn (BBC/UBS Dec 4),
  F1 Abu Dhabi finale starts Fri (Dec 4–6).

## Layout checks (run by draw.py)
- Text boxes recorded, 0 overlaps, 0 off-canvas (see build output).
- Rendered entry.png inspected: masthead, lead, 6 cards, In Brief,
  footer all legible.

## Determinism
- draw.py regenerates entry.png (Pillow, no timestamps in PNG output).
- main.py copies entry.png byte-for-byte; run twice with
  `python3 -P -s` from cwd `/` and compare sha256 (see report).
- Lesson from 20261203 round 1 (run_completes rejected): grader runs
  `python3 -P -s /bot/main.py` from cwd `/`; -P drops the script dir
  from sys.path. This main.py imports NO repository module, so the
  trap cannot trigger; verified by running the exact grader command.

## Side-chat submit checklist
- Repo target: deelyy78/makefun-news-image-20261204 (create AFTER
  4 Dec 00:00 UTC — satisfied).
- Files: main.py, draw.py, entry.png, LICENSE (MIT + SPDX line),
  README.md, NOTES.md.
- Bundle this build session + side-chat session with the kit CLI, run
  `check`, then submit.
- Do NOT submit from a scheduled/subagent session (execution-risk
  flag pattern).
