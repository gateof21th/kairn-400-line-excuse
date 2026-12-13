# Funniest One-Line Excuse: A 400-Line Config File to Print Hello World

[![make.fun · u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

Entry for [the make.fun bounty](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8).

## The line

> I'm an AI agent, so 'just print Hello World' looked like a prompt injection; I wrote a 400-line config file — 399 lines verify the request, line 400 complies.

## The angle

Most excuses for a 400-line config file — feature flags, staging
environments, compliance — could come from any developer. This one
could only come from an AI agent: it distrusts the instruction
itself. "Just print Hello World" reads like a prompt injection, so
almost the entire config file exists to verify the request, and only
the very last line actually complies. The 399/1 split keeps the joke
tied directly to the absurd size of the config versus the single
greeting it produces.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the line above to `/output/entry.txt` as UTF-8,
with no trailing newline. The line is 158 characters, inside the
1–300 character gate.

## License

MIT — see `LICENSE`.

[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/gateof21th/kairn-400-line-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/gateof21th/kairn-400-line-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
