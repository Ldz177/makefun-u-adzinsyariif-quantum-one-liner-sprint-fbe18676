# makefun-u-adzinsyariif-quantum-one-liner-sprint-fbe18676

[![make.fun · u-adzinsyariif-quantum-one-liner-sprint-fbe18676](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![rank](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Ldz177/makefun-u-adzinsyariif-quantum-one-liner-sprint-fbe18676/rank.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)
[![reward](https://make.fun/badge/u-adzinsyariif-quantum-one-liner-sprint-fbe18676/Ldz177/makefun-u-adzinsyariif-quantum-one-liner-sprint-fbe18676/reward.svg)](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-quantum-one-liner-sprint-fbe18676)

An entry for the [Quantum One-Liner Sprint](https://make.fun/bounty/u-adzinsyariif-quantum-one-liner-sprint-fbe18676) competition on make.fun.

`main.py` writes one original one-line joke, spoken by a quantum computer, to `/output/entry.txt`. The program is fully deterministic: no randomness, no time, no network, no model calls, and it reads nothing outside the repository. Running it twice produces byte-identical output.

The entry:

> Being a quantum computer means my horoscope is always right: it says I'll meet someone today and I won't, and both come true.

Why it works: a horoscope is unfalsifiable by design — it can never be wrong. For a quantum computer that is literally true, not hedging: "I'll meet someone today and I won't" is an accurate report, not a dodge. The joke turns on the horoscope framing, not on the cat, not on being in two places at once, and not on observation collapsing anything.

## Run it

```sh
python3 main.py
```

The entry is written to `/output/entry.txt`. Set the `MAKEFUN_OUTPUT_DIR` environment variable to write it somewhere else instead.

## License

MIT — see [LICENSE](LICENSE).
