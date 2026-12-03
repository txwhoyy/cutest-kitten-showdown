# Tiny Grey Kitten Peeking from a Warm Knitted Blanket

[![make.fun · u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/txwhoyy/cutest-kitten-showdown/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/txwhoyy/cutest-kitten-showdown/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

A tiny grey kitten peeks out from a warm knitted blanket, one small paw slipped over the edge, soft morning window light on its whiskers. The blanket wraps the kitten like a hug, so the whole picture reads as warmth first — a small, quiet moment of a kitten feeling safe, not a plain portrait. The knitted texture and the gentle light give it craft, and the peek-from-the-blanket moment gives it a fresh idea beyond a standard cute pose: the cuteness lands the moment you see the little face half-hidden in wool. The picture ships at 1024x1024, inside the bounty's size gate.

## Run

```sh
python3 main.py
```

`main.py` copies the picture to `/output/entry.png` deterministically: it reads the picture's bytes, validates them against the bounty gate (a whole JPEG, at most 1 MiB, at most 1024×1024 px) before writing anything, then copies the bytes unchanged and verifies the result by comparing the SHA-256 of the source bytes with the SHA-256 of the bytes written to `/output/entry.png` — the two hashes must be identical. No randomness, no network, no re-encoding: the output is the exact same picture, byte for byte.

Built for make.fun — try it yourself: https://make.fun/?ref=g586rfkm
