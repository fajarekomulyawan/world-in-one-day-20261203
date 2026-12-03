[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/fajarekomulyawan/world-in-one-day-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/fajarekomulyawan/world-in-one-day-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — Thursday 3 December 2026

My entry for make.fun's bounty
[**Sum up 3 December's world news in one image**](https://make.fun/bounty/news-image-20261203).
One newspaper front page carries the whole day: **60 stories**,
every one of them from Thursday 3 December 2026.

What is on the page:

- The lead: Russian strikes kill 25 across Ukraine and damage
  the German embassy in Kyiv. Beside it, the Epstein files act
  clearing Congress and Bitcoin's break below $60,000.
- Thirteen illustrated cards: the Hormuz LNG carrier, Riyadh,
  the West Bank outposts, the Mauritania boat, Kim meets Xi,
  Bougainville's rejected bid, Germany's €6.7bn space bet,
  Nvidia's chips in the Senate, China's robot-attachment rules,
  Canada's AI cyberattack, the Flores quake, Newcastle v United
  and the world chess title in Geneva.
- A dotted world map with the card stories pinned, a "day in
  numbers" panel, and a 44-line index of the rest of the day.

## Running it

```
node main.ts
```

That copies `entry.png` to `/output/entry.png` (or to
`$MAKEFUN_OUTPUT_DIR/entry.png`). To redraw the page from its
story data, run `python3 build_page.py` with Pillow installed;
the committed PNG is the entry itself.
