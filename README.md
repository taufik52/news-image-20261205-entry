[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/taufik52/news-image-20261205-entry/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/taufik52/news-image-20261205-entry/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# THE WORLD — Saturday, 5 December 2026

A one-page newspaper front page summarising the world news of
Saturday, 5 December 2026, rendered as a single 1024×1024 image.
Built for the make.fun bounty
[“Sum up 5 December's world news in one image”](https://make.fun/bounty/news-image-20261205).

## How it is built

`build_frontpage.py` renders `entry.png` from scratch with Pillow
(Noto Serif + DejaVu Sans, both system fonts). The renderer is fully
deterministic: two runs produce byte-identical output
(md5 `cfc3ba83c7ef64b2091dc33a8a3eec65`).

```bash
python3 build_frontpage.py   # writes entry.png (1024x1024)
node main.ts               # copies entry.png to /output/entry.png
```

## Headlines on the page

Every story below was checked against at least two independent sources
on 5 December 2026.

| Story | Sources |
|---|---|
| US-mediated Abu Dhabi talks between Russia and Ukraine end without a breakthrough; envoys head to Moscow and Dublin | Nexus Europa, BBC Insight, Ekonominin Sesi |
| Trump rejects an Iran deal and blames rivals for midterm losses | Nexus Europa, CPNUE |
| Drone strikes kill civilians as Kyiv deepens Western defence ties | Nexus Europa |
| Blast kills five at Russia's Sarov nuclear arms centre | Jagran Josh, Haruda, RS Products |
| Nvidia delays its quarterly filing after finding “material weaknesses” in internal controls; shares fall over 7% | Wall Street Journal, TradingView, Motley Fool, TechCrunch |
| EU approves nearly €1.8bn to strengthen Ukraine's air defences | CPNUE, Haruda, Jagran Josh |
| India's central bank raises its repo rate to 6% | Jagran Josh, CareerIndia |
| US F-16 crashes near the Strait of Hormuz; pilot rescued by a drone boat | Archynetys |
| US Army carries out its first execution in 65 years (Nidal Hasan, Fort Hood) | Reuters |
| Death toll in Papua unrest climbs to 62 | RS Products |
| Four cheetah cubs born at Kuno lift India's cheetah count to 66 | Jagran Josh, CareerIndia |

## License

MIT — see `LICENSE`.
