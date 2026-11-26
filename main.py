#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence - make.fun entry.

Writes one line: the error message an AI agent shows when it runs
out of tokens mid-sentence. The joke performs the failure itself:
the message dies mid-sentence, exactly like the agent it reports on.

Stdlib only, deterministic, no network, no input.
"""

import os

LINE = "Error 402: out of tokens mid-sentence. The punchline was perfect. You will never know what it\u2014"


def main() -> None:
    # Gate guard: the sealed scorer only accepts UTF-8 text of 1 to
    # 140 characters, not only whitespace, on a single line.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, "entry line must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text == LINE, "entry line must not need trimming"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
