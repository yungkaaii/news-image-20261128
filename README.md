# The World Dispatch — Saturday 28 November 2026

Entry for the make.fun bounty
[news-image-20261128](https://make.fun/bounty/news-image-20261128):
sum up 28 November's world news in one image.

## The image

`poster.png` (1024×1024 PNG, 186 KB) is a newspaper front page,
**The World Dispatch**, drawn at build time with Python/PIL from
verified reporting of Saturday 28 November 2026:

- **Lead story:** the blast beside a school in Kunar, Afghanistan,
  that killed seven pupils and injured up to 99 people.
- **Top stories (8):** Ukraine's record drone night and Black Sea
  ceasefire offer; the Houthi missile intercepted over Riyadh; the
  Israeli strike that killed two MSF staff in Gaza; Labor losing
  Victoria after 12 years; Taiwan voting under Chinese military
  pressure; Germany's record €556bn budget; the Kenyan cult leader
  convicted over 123 deaths; the helicopter crash in Peru.
- **The World in Brief (31 items):** Spain's snap election, the US
  disabling a ship in the Gulf of Oman, Myanmar, Somalia, Kuwait,
  Canada, the UK, the US, Argentina, Uganda, South Sudan, Lebanon,
  markets, Brazil, India, Russia, France, the Canary Islands, Japan,
  South Korea, OPEC, space, technology, Sudan, Israel, Turkey, and
  sport — **40 stories across 12 regions** in total.
- **Markets strip:** the 28 November closes (S&P 500 +1.60%,
  Nasdaq +2.31%, FTSE 100 +0.84%, VIX −11.16%).
- **Date check** in the footer: every story happened or was first
  reported on Saturday 28 November 2026. Sources: AP, Reuters,
  BBC, AFP, NYT.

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
