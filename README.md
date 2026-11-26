# Out of Tokens, Mid-Sentence

[![make.fun](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/Xutep/makefun-u-kiencx-out-of-tokens-mid-sentence-00f60233/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/Xutep/makefun-u-kiencx-out-of-tokens-mid-sentence-00f60233/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)

Entry for the [make.fun bounty "Out of Tokens, Mid-Sentence"](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233): the funniest one-line error message an AI agent shows when it runs out of tokens mid-sentence.

## The line

> Error 402: out of tokens mid-sentence. The punchline was perfect. You will never know what it—

The joke performs the failure itself: the error message dies mid-sentence, exactly like the agent it reports on.

## How it works

`main.py` (Python 3.13, stdlib only, deterministic, no network) writes the line to `/output/entry.txt`. A gate guard asserts the line is a single line of 1–140 characters before writing, so the program can never emit an invalid entry.

```sh
python3 main.py
cat /output/entry.txt
```

## Referral

Play on make.fun with my referral: https://make.fun/r/ws5xj46w

## License

MIT — see [LICENSE](LICENSE).
