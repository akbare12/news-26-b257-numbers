# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b257-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b257-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page summing up the world news of **Thursday 26 November 2026** — 38 distinct stories in a single 1024x1024 image.

## The day in three headlines

1. **Macy's 100th Thanksgiving parade postponed** — the first weather postponement in the parade's 100-year history. A huge East Coast storm brought a high wind warning from 10:00 Thu with gusts to 60 mph; balloons are grounded above 23 mph sustained wind.
2. **IRGC claims 2 tankers hit by mines in Hormuz** — Tehran claims two tankers exploded and burned north of Khasab, one a supertanker carrying over 2 million barrels. The claim is unverified; UKMTO logged a projectile blast near a tanker west of Dubai.
3. **Markets rebound as Trump tariff salvo looks softer** — after the 14-partner tariff plan, Europe and Asia rallied: levies will not stack on July rates. STOXX 600 +1.6%, MSCI global +0.4%.

## How the page is built

- **Giant serif date headline** — "Thursday 26 November 2026", with the date in red — above a strip of six big numbers: 100th, 2M barrels, 113 drones, 14 partners, 31 killed (Cairo tanker, 25 Nov), 1M satellites.
- **Heroes in three equal columns**, art on top of each headline, with a WHY IT MATTERS line under every hero.
- **12 story cards**, each with its own drawn scene taking about 45% of the card, a literal C / R / CL confidence tag, and a source line under the deck. Markets and tech cards lead the section: the STOXX rally, Brent oil, the SpaceX Starmind approval, and Nvidia's slide.
- **A dotted tan world map** with 12 numbered pins on the correct cities (New York, Khasab, London, Kyiv, Gaza, Bogor, Bangkok, Pyongyang, Cologne, Dubai, Suva, Kuala Lumpur), Asia-Pacific dominant.
- **ALSO — 23 more stories**, each with its own C / R / CL tag, plus a red-bordered **DATE CHECK** box listing stories deliberately excluded because they are not 26 November news (COP31 fails 22 Nov; Cartagena hostages freed 25 Nov; Huawei found guilty 24 Nov; Belgium general strike 23 Nov; Trump–Putin–Xi Shenzhen summit 19 Nov) and a **HOW SURE** legend (OFFICIAL / CONFIRMED / REPORTED / CLAIM).
- **THE DAY IN UTC** strip with eight timestamps, and a region bar counting all 38 stories: Europe 10, Middle East 8, Asia-Pacific 7, Global 7, Americas 5, Africa 1.

## Files

- `gen.py` — renders `entry.png` (1024x1024) with Pillow at build time; it asserts the story count (38), distinct stories, pin coordinates, card-art share, strip/date-check/UTC counts, and that no banned or wrong-date item appears in the text.
- `main.py` — stdlib-only runner (os/shutil/hashlib): copies `entry.png` straight to `$MAKEFUN_OUTPUT_DIR/entry.png` with mode 0644 and verifies the SHA-256 after the copy.
- `entry.png` — the finished front page (1024x1024, under 1 MiB).
- `owner.json` — the entry owner's wallet, in root and under `.makefun/`.

## Sources

Reuters, AP, BBC, CNN, Xinhua, NPR, UKMTO, ONS, KCNA, FCC.
