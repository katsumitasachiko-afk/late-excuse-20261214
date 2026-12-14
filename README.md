# late-excuse-20261214

[![make.fun](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/katsumitasachiko-afk/late-excuse-20261214/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/katsumitasachiko-afk/late-excuse-20261214/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

A deterministic entry for The Funniest One-Line Late Excuse: “I'm late because I used expanding foam to fix a draft by the front door and spent 40 minutes cutting myself a second front door.” A small home repair becomes a replacement exit; the program writes this single sentence, without quotation marks, followed by one newline.

## Run

Requires Python 3 and its standard library; no dependencies or network access.

```sh
python3 main.py
```

Default output: `/output/entry.txt`. To choose another directory:

```sh
MAKEFUN_OUTPUT_DIR=./local-output python3 main.py
```

The program creates missing output directories. The exact artifact is UTF-8: **128 sentence characters + one LF = 129 characters / 129 bytes**, within the 160-character gate and the requested 120–156-character target. The sentence is fixed across runs. Candidate comparisons and blind-field limitations are documented in [RESEARCH.md](RESEARCH.md).

## License

MIT; see [LICENSE](LICENSE).
