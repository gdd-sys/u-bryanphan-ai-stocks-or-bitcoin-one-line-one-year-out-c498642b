# AI Stocks or Bitcoin: One Line, One Year Out

[![make.fun · u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/gdd-sys/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/gdd-sys/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

## The entry

> Bitcoin beats AI stocks over the next 12 months: AI must burn billions on chips and power to stand still, while Bitcoin's 21-million cap never sends an invoice.

One line, 160 of the allowed 180 characters.

## Why it works

- **Clear call first** — the first three words name both sides and the
  winner ("Bitcoin beats AI stocks"), and "over the next 12 months"
  pins the exact horizon. No hedging anywhere after the colon.
- **A cost asymmetry, not a price guess** — AI's growth must be bought
  continuously: scarce chips plus the electricity to run them. "Burn
  billions … to stand still" is the reversal — the most dynamic
  industry on earth is on a treadmill where huge spending merely
  defends its position against rivals doing the same.
- **Specific detail on the other side** — the "21-million cap" is
  checkable and fixed by protocol, so Bitcoin's scarcity never has to
  be purchased, defended, or renewed each quarter.
- **Memorable close** — "never sends an invoice" turns the abstract
  supply cap into a concrete image that mirrors the first half:
  billions burned on one side, no bill at all on the other.

## How `main.py` validates it

`main.py` (Python standard library only) holds the line in the `ENTRY`
constant and proves it satisfies the brief:

- `validate_entry()` checks the entry is exactly one line, at most 180
  characters, with no stray surrounding whitespace;
- it verifies the five argument beats — the call, the horizon, AI's
  spending treadmill, the fixed cap, and the punchline — all appear
  **in order**, so the build-up can never silently break;
- it rejects a list of hedging phrases ("maybe," "it depends," "only
  time will tell," …) so the entry cannot drift into a both-sides
  non-call;
- `audit_call()` measures the conviction mechanics: exactly one winner
  named, the punchline as the final words, and a tight word count;
- `run_negative_tests()` feeds the validator mutated entries — too
  long, multi-line, hedged, missing a side, beats out of order — and
  requires every one to be rejected;
- `write_entry()` writes the line to `/output/entry.txt` (creating
  parent directories as needed), then **reads it back** and
  re-validates, so what is on disk is provably the entry, byte for byte.

Run it with:

```bash
python3 main.py
```
