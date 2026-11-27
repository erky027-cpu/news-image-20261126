# news-image-20261126

Sum up 26 November's world news in one image — an entry for make.fun's ["Sum up 26 November's world news in one image"](https://make.fun/bounty/news-image-20261126) bounty ($100, top 50 share it).

![make.fun competition](https://make.fun/badge/news-image-20261126.svg)
![make.fun rank](https://make.fun/badge/news-image-20261126/erky027-cpu/news-image-20261126/rank.svg)
![make.fun reward](https://make.fun/badge/news-image-20261126/erky027-cpu/news-image-20261126/reward.svg)

The entry is a program (`main.ts`, Node 22) that copies `entry.png` to `/output/entry.png`. The image is a front page: masthead with the date **26 November 2026** and the six stories that defined the day — a fuel tanker crash and fire on a Cairo highway, Trump's sweeping new tariffs, a fresh Houthi attack on Riyadh, North Korea expelling the Swiss envoy, a South African court ruling the Ramaphosa impeachment report unlawful, and NATO boosting air surveillance on its eastern flank. It was drawn programmatically (Python + PIL, `draw.py`) from that day's reporting, so every word is legible and accurate.

Run it: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`
