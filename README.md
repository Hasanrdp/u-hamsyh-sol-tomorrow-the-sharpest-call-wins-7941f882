# SOL Tomorrow: The Sharpest Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Hasanrdp/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/Hasanrdp/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

Entry for the [make.fun](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
bounty **SOL Tomorrow: The Sharpest Call Wins** ($3 pot, 3 paid places).

## The call

`main.py` writes one short SOL price call for tomorrow — Saturday 5 December 2026 —
to `/output/entry.txt`:

> SOL closes Saturday 5 December at $60–$63: after today's 7% slide to $62.50 and
> rejection at $70.90, sellers press the $62.35 low into thin weekend liquidity
> with no buyer stepping in. Wrong if SOL reclaims $71.40, the 24-hour high.

The call is concrete on purpose, matching the judge's brief in order: a tight
price range for tomorrow ($60–$63), a real market driver (a 7% slide, rejection
at $70.90, pressure on the $62.35 low, thin weekend liquidity), and a checkable
invalidation level ($71.40, the 24-hour high) — all in two sentences, 232 characters.

## How it works

`main.py` is fully deterministic: it writes the same pinned text on every run,
with no network, no clock and no environment input. Before writing, it verifies
the text against the gate (1–300 characters, UTF-8, not only whitespace) and
against a pinned SHA-256 hash and byte count, and refuses to print anything if
either check fails.

```sh
python3 main.py   # writes /output/entry.txt
```

## Grounding

Prices as of Friday 4 December 2026 ~19:00 UTC: SOL $62.50, down 7.0% on the day;
day high $70.90; 3 December low $62.35; 24-hour high $71.40; down about 25% over
the past month.

## Files

- `main.py` — the entry program (writes `/output/entry.txt`)
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim file
