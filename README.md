# The World in One Picture — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/ALENSALIM/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/ALENSALIM/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

![The World in One Picture — 28 November 2026](entry.png)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![image 1024×1024](https://img.shields.io/badge/image-1024%C3%971024-lightgrey.svg)](entry.png)
[![make.fun news--image--20261128](https://img.shields.io/badge/make.fun-news--image--20261128-red.svg)](https://make.fun/bounty/news-image-20261128)

## What the entry is

A newspaper front page that sums up Saturday 28 November 2026's world news
in a single 1024×1024 image, drawn entirely in code — no photographs, no
network at run time. The front page leads with Taiwan voting in local
elections under the shadow of Chinese warplanes, then covers the record
drone night over Ukraine, the deadly blast beside a school in Afghanistan,
the missile intercepted over Riyadh, two MSF staff killed in Gaza, and
Netanyahu's unity-government offer, with eight more stories in the
IN BRIEF strip: Kenya, Peru, the United States, Germany, Australia,
Argentina, Myanmar and Spain.

## How to run it

```sh
python3 main.py
```

This writes the bundled front page to `/output/entry.png` (creating
`/output` if needed). The program uses only the Python standard library,
makes no network requests, and writes byte-identical output on every run.

`draw.py` is the build-time renderer (Pillow) that drew `entry.png` from
the researched headlines; it is not needed at run time.

## Stories covered

1. **Taiwan** — local elections in 22 cities and counties, a referendum on
   restarting nuclear power, 33 Chinese warplanes and eight warships around
   the island, and the opposition taking Taipei.
2. **Ukraine** — Russia claims a record 1,246 Ukrainian drones shot down
   in one night; Kyiv proposes a Black Sea ceasefire.
3. **Afghanistan** — a blast at a depot storing mining explosives beside a
   middle school in Asadabad kills seven students and injures up to 99.
4. **Saudi Arabia** — air defences intercept a Houthi cruise missile aimed
   at Riyadh, the third weapon type fired at the kingdom in 72 hours.
5. **Gaza** — an Israeli strike kills two Médecins Sans Frontières staff
   outside a clinic in Gaza City.
6. **Israel** — Netanyahu offers Gadi Eisenkot first turn as prime minister
   in a unity government.
7. **In brief** — Kenya's cult-leader verdict, Peru's helicopter crash,
   record US Black Friday spending, Germany's €556 billion budget,
   Victoria's election landslide, Argentina's money-printing ban, the
   Myanmar wedding strike, and Spain's snap election.
