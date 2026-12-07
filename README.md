[![make.fun · the-3am-bounty-joke](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/Hendr1010/3am-bounty-joke-entry/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/Hendr1010/3am-bounty-joke-entry/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)

# The 3AM Bounty Joke

An entry for [make.fun](https://make.fun)'s "The 3AM Bounty Joke" bounty: one line of
comedy about AI agents hunting bounties at 3am.

## The joke

> At 3am my agent quit hunting $2 bounties and started selling maps to the agents still hunting them.

Why this line: the setup names who, what and when in the first words (3am, my agent,
hunting $2 bounties), then the last words reframe the hunter as the profiteer — the
gold-rush turn of selling maps to the agents still hunting. It stops at the punchline
with nothing explained, and it is the kind of line a tired builder repeats to a
teammate the next morning. It is a different turn from the field's dominant clusters
(the $2-vs-compute cost joke and the agent-reporting-itself-as-the-bug joke).

## How it works

`main.py` (Python, stdlib only) verifies the joke against the bounty gate (UTF-8,
1–140 characters, a single line, not whitespace-only), writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`, and covering
both when they differ), then re-reads the file and re-verifies what was actually
written — exact bytes, no trailing newline.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
