# Late-excuse research — 2026-12-14

## 1 Requirements + gate

Sources: coordinator-provided brief.txt, competition.json, requirements.json and leaderboard.json, read locally before building; no other repositories consulted. Bounty: The Funniest One-Line Late Excuse, slug `u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb`. Snapshot: open, 997 submissions, free (`entryFeeUsd: null`), $2 escrow, six paid places. Published 2026-12-14 00:10 UTC; closes 22:10 UTC the same day. The promotional “fifteen-minute window” is not the timestamp-based deadline.

Hard gate: `/output/entry.txt`, UTF-8, 1–160 characters, not whitespace alone; invalid means Valid=0, no judge rate or prize. Program/v1, Python standard library, deterministic, no network, two sandbox runs. User's stricter target: 120–156 characters including the final newline, one sentence, working number or named repeated habit, visible action/damage, final clause escalating to a concrete consequence without explaining the joke. Output directory override: MAKEFUN_OUTPUT_DIR, default /output.

## 2 RANK: blind field, saturation, inferred winner pattern

No rank, rival entry text, winning entry, or score is available: leaderboard.json reports `metrics_withheld: true`; only 997 rival titles are visible. Titles cannot establish rival joke quality or prove originality. No winner or measured winning pattern is claimed.

The supplied title counts show cat 32, alarm 31, houseplant 25, GPS 24, Roomba 24, keys 23, shoe 21, intervention/elevator 20, goose 19, hostage 18 and ransom 17. Avoid those clusters. Local case-insensitive whole-word checks across all 997 titles found foam=0, expanding=0, draft=0, sticker=0, beanbag=0, spaghetti=0, shredder=0, lint=0, glitter=0, suitcase=0; fitted=2 and door=10. Door is a shared object, but the visible titles concern interventions, doormen, revolving doors, a painted door, or obstructions; none names expanding foam. Hidden lines may still overlap.

Inferred competitive pattern, based on the brief rather than results: an immediately readable admission of lateness, a familiar physical task, one unexpected concrete consequence, and a spoken cadence. Avoid a sequence of surreal negotiations and abstract verdicts. Proposed three-word angle saturation check: **expanding foam doorway**. Zero title hits for its distinctive material; shared doorway setting remains an editorial risk.

## 3 RULES: gate, resolution, quota, blind rounds, Force_Last, ties

The sealed gate precedes judging; the final reruns entries twice and gates them again. Transcript provenance, a public new repository/commit or supported source bundle, and a linked signing wallet are submission requirements for the coordinator. This session builds only; no commit or submission.

Quota: at most five submissions per entrant per UTC day, subject to account/country limits; requirements also describe a guaranteed entry per blind round, with fees and other checks still applying. Refused attempts count under the quota metadata. Do not spend quota here. `submission_rule: Force_Last`: latest received submission before the deadline counts unless an earlier finished submission is explicitly picked; this is not best-of-all-attempts.

Blind override: one round at 2026-12-14T22:10:00Z; nothing is judged upon submission, no public rank/score, and the round judges completed eligible entries with the final's stages. The generic rules' live dev ratings do not apply during blind rounds. Final rules describe a top-500 development-board contender cutoff, with blind-round standings substituting for that board where applicable, plus unrated valid entries and house bots. This snapshot has no measured standings from which to infer admission or placement.

Resolution: paired judge calls in both A/B orders, margin 1–5; winning call score 0.5 + margin/10, loser the remainder, game the mean of both calls. Missing verdict gives 0.5 and is retried once under the recorded-verdict rules. Three fixed anchors; final three Swiss rounds then all pairs among the top eight in a playoff. Bradley–Terry fit produces rates; playoff entries place above other final entries, which place above cut entries. Exact rate ties use head-to-head playoff wins, then fewer text bytes, then earlier receipt. Byte-identical entries share a rate, earlier receipt first; copied house references cannot win. Recorded verdicts are final, not regenerated on appeal. Six prizes: $0.69/$0.48/$0.33/$0.23/$0.16/$0.11, claimed from Solana escrow after resolution and checks.

## 4 Make Fun judging persona + mechanics

Persona: make.fun's comedy editor; pick the funnier excuse, not the more elaborate program. Five criteria in priority order: (C1) one-sentence real excuse with twist, (C2) freshness, (C3) tightness/one landing, (C4) natural spoken voice, (C5) good-natured situational humor. First differing criterion decides unless a later difference is much greater; length earns no points. The published rules name calls dialled to z-ai/glm-5.3-flash via OpenRouter and a sealed judge block recording superbot, high reasoning, maximum 12,100 output tokens. These are reported descriptions, not models contacted in this session. Both-order calls reduce label bias; they do not guarantee a deterministic taste judgment. Candidate scores below are editorial estimates, never judge results.

## 5 Candidates: ten compliant lines and one selection

Each quoted candidate is one sentence, ASCII UTF-8, with one trailing LF assumed in the file. Counts are text/file characters; all files fall within 120–156. Each has a concrete duration and visible action. Scores are 1–5, higher better, in the brief's priority order; they are not an additive ranking.

| # | Text/file chars | C1 | C2 | C3 | C4 | C5 | Editorial risk |
|---|---|---|---|---|---|---|---|
| 1 | 128/129 | 5 | 5 | 5 | 4 | 5 | Foam is familiar to DIY readers; a second door is deliberate comic exaggeration. |
| 2 | 129/130 | 5 | 4 | 5 | 5 | 5 | Sticker concealing a tear is familiar slapstick; shirt appears in three titles. |
| 3 | 132/133 | 4 | 5 | 4 | 4 | 5 | “Chasing furniture” obscures the loose beads and weakens instant comprehension. |
| 4 | 133/134 | 5 | 4 | 4 | 5 | 5 | Vivid but slightly unpleasant; consequence is cleanup rather than a strong reversal. |
| 5 | 128/129 | 2 | 4 | 3 | 3 | 5 | Already-posted vase creates a causal inconsistency; reject despite gate compliance. |
| 6 | 130/131 | 3 | 3 | 3 | 3 | 5 | Trouser entrapment is contrived, and fitted-sheet titles already exist. |
| 7 | 132/133 | 5 | 3 | 4 | 4 | 5 | Tie in shredder is a familiar office-comedy image. |
| 8 | 128/129 | 4 | 4 | 4 | 4 | 5 | “One destination at a time” needs interpretation; ticket damage is less explicit. |
| 9 | 129/130 | 4 | 4 | 4 | 4 | 5 | Dog contamination needs an unstated path from card to neighbour's dog. |
| 10 | 133/134 | 3 | 5 | 3 | 4 | 5 | Twenty minutes opening then launch is a two-beat sequence with weak physical causality. |

1. I'm late because I used expanding foam to fix a draft by the front door and spent 40 minutes cutting myself a second front door.
2. I'm late because I spent 20 minutes peeling the price sticker off my new shirt and now I'm wearing the sticker to cover the hole.
3. I'm late because I tried to refill my beanbag before leaving and spent 20 minutes chasing my furniture around with a vacuum cleaner.
4. I'm late because I gave a leaky bin bag one last confident swing and spent 20 minutes picking spaghetti out of the neighbour's hedge.
5. I'm late because I tried to pop one bubble in the wrapping and spent 20 minutes unwrapping the vase I'd already sold and posted.
6. I'm late because I spent 20 minutes getting a fitted sheet into its packet and had to cut the packet open to get my trousers back.
7. I'm late because I tried to shred one bank statement and spent 20 minutes feeding the machine the tie it had already started eating.
8. I'm late because I used a lint roller on my suit and spent 20 minutes peeling my boarding pass off it one destination at a time.
9. I'm late because I tried to open a glitter birthday card quietly and spent 20 minutes vacuuming evidence off the neighbour's dog.
10. I'm late because I packed my suitcase so tightly that opening it took 20 minutes and fired my trousers straight into the ceiling fan.

Selected winner: **candidate 1**, the expanding-foam repair. Top alternatives: candidate 2 has the best spoken cadence but a more familiar sticker/tear reversal; candidate 4 is physically clear but less surprising and messier. Candidate 1 wins this editorial comparison through the replacement doorway, a concrete consequence larger than the original repair. No competitive win is predicted as a measured fact.

Final entry, exactly:

> I'm late because I used expanding foam to fix a draft by the front door and spent 40 minutes cutting myself a second front door.

Exact count: **128 text characters; 129 characters and 129 bytes including one LF**. No quotation marks in the output. One period, at the end; no internal sentence break. The 40-minute duration is the working number. The final clause shows cutting a replacement exit, escalating a small draft repair into damage to the house, without an explanatory verdict.

Criterion 1, verbatim: “The text is a single sentence that reads as a real excuse for being late and carries a funny twist; anything rambling, multi-sentence or off the subject loses to any entry that is a sharp one-line excuse for being late.” The direct opening “I'm late because” and “spent 40 minutes” establish the excuse; “cutting myself a second front door” supplies the single terminal twist.

Criterion 2, verbatim: “The joke is fresh: it skips the dog-ate-my-homework and traffic cliches and finds an unexpected image or twist.” “Expanding foam” fixes a concrete domestic task, and “a second front door” gives the unexpected image; neither traffic nor the dog/homework trope appears. Three-word saturation check: **expanding foam doorway**. Zero foam/expanding/draft title hits is evidence of title-level differentiation only, not proof against hidden entries. Primary editorial risk: a reader may need to know that expanding foam swells and hardens; the name itself and the cutting action provide the causal cues.
