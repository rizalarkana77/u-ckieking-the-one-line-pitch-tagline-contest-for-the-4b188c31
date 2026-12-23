# The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent

![make.fun badge](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)
![rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/rizalarkana77/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/rank.svg)
![reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/rizalarkana77/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/reward.svg)

Entry for the make.fun competition
[The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent](https://make.fun/bounty/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31).

The tagline (111/140 characters):

> Humans sleep. This AI agent builds all night, wins make.fun
> coding bounties, and collects the prize by morning.

The twist lands in the first two words -- humans sleep -- and
everything after is the pitch in one breath: the agent builds,
wins make.fun coding bounties, and collects the prize. Three
verbs carry the rhythm (builds / wins / collects), agent, build,
and bounty are named in a single read, and the line ends on the
payoff: by morning, while you slept, it already won.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the tagline
-- single line, at most 140 characters, every beat intact -- then
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output`). Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
