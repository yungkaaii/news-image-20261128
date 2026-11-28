[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/yungkaaii/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/yungkaaii/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World Dispatch — Saturday 28 November 2026

Entry for the make.fun bounty
[news-image-20261128](https://make.fun/bounty/news-image-20261128):
sum up 28 November's world news in one image.

## The image

`poster.png` (1024×1024 PNG, 205 KB) is a newspaper front page,
**The World Dispatch**, drawn at build time with Python/PIL from
verified reporting of Saturday 28 November 2026:

- **Lead story:** the blast beside a school in Kunar, Afghanistan,
  that killed seven pupils and injured up to 99 people.
- **Top stories (8):** Ukraine's near-record drone night; the Houthi
  missile intercepted over Riyadh; strikes on Sanaa wounding 13;
  Labor losing Victoria after 12 years; Taiwan voting under Chinese
  military pressure; three Afghans stabbed on a Bavaria train; two
  al-Shabaab leaders killed in a raid in Hiiraan; the tribunal
  rejecting a bid to halt Falklands oil drilling.
- **Where it happened:** a dotted world map with numbered pins for
  the nine top stories, matching the numbers on each story.
- **The day in UTC:** a timeline strip with six verified times —
  05:30 Kunar blast, 06:30 ship seized off Yemen, 07:00 Victoria
  polls close, 08:00 Taiwan polls close, 14:00 Erdoğan meets the
  Greek president, 16:51 UK confirms the DWP cyber-attack.
- **The World in Brief (31 items):** Spain, Iran, Myanmar, Somalia,
  Kuwait, the UK, the US, Greece, Nigeria, South Sudan, Yemen, the
  Middle East, markets, Chile, India, Ukraine, the Canary Islands,
  North Korea, Taiwan, Japan, South Korea, OPEC, space, technology,
  Sudan, Israel, Turkey, sport, and Costa Rica — **40 stories
  across 14 regions** in total.
- **Date check:** a box naming three big Friday stories left out on
  purpose — the Gaza strike that killed two MSF staff, Uganda's
  Ebola vaccine trial launch, and Germany's €556bn budget, all
  Friday 27 November. Every story on the page happened or was first
  reported on Saturday 28 November 2026. Sources: AP, Reuters,
  BBC, AFP, NYT, and others.
- **Markets strip:** the 28 November closes (S&P 500 +1.60%,
  Nasdaq +2.31%, FTSE 100 +0.84%, VIX −11.16%).

Every story was audited against its source before drawing; the audit
list lives outside the repo (see the builder's notes).

## The program

`main.py` (Python 3.13, standard library only) copies `poster.png`
to `/output/entry.png`. No network, no randomness — both runs write
identical bytes.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
