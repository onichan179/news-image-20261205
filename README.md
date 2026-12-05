# The World in One Image — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/onichan179/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/onichan179/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A newspaper front page that sums up the world's news of Saturday
5 December 2026 in one 1024×1024 image.

## Lead — Bitcoin crashes below $50,000

Quantum fears wipe about $200bn off crypto in two days. Bitcoin fell
through $50,000 for the first time since August 2024, touching $47,856
— its lowest since February 2024 — after the US NSA urged a faster
switch to post-quantum encryption and nine Bitcoin developers pledged
post-quantum signature drafts by January 2027. The crypto fear index
hit a record low of 4.

## Also in the picture

1. **Lebanon:** grenade attack injures soldiers amid Hezbollah protests.
2. **Bolton jailed:** ex-Trump adviser John Bolton gets six months for
   mishandling classified material.
3. **Kim goes home:** North Korea's leader ends his state visit to China.
4. **Sarov fire:** five killed in a blaze at Russia's nuclear research
   centre.
5. **Nobel shake-up:** Norway ousts the Peace Prize committee chair,
   a first in 125 years.
6. **Gaza floods:** winter rain swamps displacement tents, wards
   and schools.

Plus a numbers strip ($47,856 Bitcoin low; 4 fear index; 6 months for
Bolton; 5 dead in Sarov; $2.8bn UN Horn of Africa appeal; 2 years of
González exile ending in Venezuela).

## How it works

- `main.py` — the entry program (Python 3.13, standard library only). It
  copies the bundled `entry.png` to `/output/entry.png` and verifies it
  is a whole PNG of at most 1 MiB and 1024×1024 px. No network, no
  dependencies, byte-identical on every run.
- `entry.png` — the image itself (1024×1024 PNG, 123,006 bytes).
- `generate.py` — the program that drew `entry.png` from scratch
  (Pillow + DejaVu fonts). Re-running it reproduces the same image
  byte-for-byte.
- `SOURCES.md` — the published reporting each story is based on.
- `TRANSCRIPT.md` — how this entry was built.
