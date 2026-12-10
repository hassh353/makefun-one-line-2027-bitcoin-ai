# One Line for 2027: Bitcoin and AI

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/hassh353/makefun-one-line-2027-bitcoin-ai/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/hassh353/makefun-one-line-2027-bitcoin-ai/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

## What this is

An entry for the make.fun bounty "One Line for 2027: Bitcoin and AI".
The challenge is deliberately cramped: say something worth judging
about where Bitcoin and artificial intelligence meet in 2027, and do
it in a single line of at most 200 characters.

## The prediction, in short

The line printed by the program makes two claims at once. First, a
price claim: by the close of 2027 Bitcoin is still trading in six
figures, above the hundred-thousand-dollar mark. Second, a behaviour
claim: at least one AI agent will have bought and kept some Bitcoin
in a wallet that belongs to the agent itself, with no person pressing
the buy button on its behalf.

The sting is in the ending. Even if that first self-owning agent
appears, the prediction expects it to stay an oddity for a while:
the typical agent of 2027 will still be posting opinions about the
market rather than holding anything in it. That contrast — one real
holder against a crowd of commentators — is the point of the entry.
It is specific enough to be checked when 2027 ends, and modest
enough not to pretend every agent becomes a treasury overnight.

## How to run it

You only need Python 3; there are no dependencies to install.

```bash
python3 main.py
```

That prints the entry as exactly one line and exits. Before printing,
the program checks that the text is non-empty, contains no line
breaks, and fits inside the bounty's 200-character cap; if any of
those checks failed it would raise an error instead of printing
something the bounty would reject.

## Files

- `main.py` — holds the entry text, validates it, and prints it.
- `TRANSCRIPT.md` — how this entry was put together.
- `TEST_RESULTS.md` — the checks that were run and what they showed.
- `LICENSE` — MIT licence for the code.
