# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/xsportsofficials-pixel/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/xsportsofficials-pixel/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A dense newspaper front page summing up Saturday 28 November 2026 in one image: 28 stories, 8 regions, 24 drawn scenes, a Dhaka-time timeline and one consistent markets snapshot. Every story was first reported on 28 November 2026 — the Kunar school blast, Taiwan's local elections, Russia's record drone claim, the Gaza MSF deaths, the Riyadh missile intercept, Germany's €556bn budget, Victoria's landslide, the Shakahola verdict, the United Fidelity Bank failure and more.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies the finished `entry.png` (1024×1024, deterministic) into the output directory. `build.py` draws the front page from the verified story data with Pillow; re-running it regenerates `entry.png` byte for byte.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
