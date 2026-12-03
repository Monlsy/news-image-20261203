# The World in One Page — 3 December 2026

[![make.fun](https://make.fun/api/competitions/news-image-20261203/badge)](https://make.fun/c/news-image-20261203)
[![prize $100](https://img.shields.io/badge/prize-%24100-brightgreen)](https://make.fun/c/news-image-20261203)
[![license MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Entry for the [make.fun bounty “Sum up 3 December's world news in one image”](https://make.fun/c/news-image-20261203) — $100, shared by the top 50 entries.

## The image

One newspaper front page, 1024×1024, summing up Thursday 3 December 2026:

- **Lead — Kim in Beijing:** Kim Jong Un's first state visit to China in 15 years; Xi Jinping hosts him at the Great Hall of the People, both sides agreeing to tighten ties.
- **Obituaries — Buffett, 96, and Caine, 93:** Warren Buffett, the “Oracle of Omaha”, and Sir Michael Caine, two-time Oscar winner, both died on 1 December; the tributes led the world's front pages on 3 December.
- **Washington — Epstein files bill goes to Trump:** the US Senate unanimously passed a second Epstein files bill (House 419–4), letting victims, states and Congress sue the Justice Department for withheld records.
- **Atlantic — 224 dead as migrant boat sinks:** a boat carrying 395 people from Senegal to Spain's Canary Islands capsized off Nouadhibou, Mauritania; 171 survived.
- **New Delhi — India votes for an 850-seat Parliament:** the Lok Sabha passed delimitation and women's reservation bills (363 votes), 790 → 850 seats with a 33% women's quota.
- **Space & weather — China tested a space weapon, Pentagon says:** an October low-orbit test, first reported by Reuters; extreme rain flooded Southern California.

Sources: AP, Reuters, BBC, CNN, WSJ, Berkshire Hathaway, Xinhua. All facts as reported 1–3 December 2026.

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies the bundled
`entry.png` to `/output/entry.png`, after checking its SHA-256, its size
(≤ 1 MiB) and its 1024×1024 dimensions, so both runs write identical bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# verified: 245956 bytes sha256=663b31450ab7afbd8a0bed03c3cf4644197cfd44c9fc09a8f017ab800c6f95b4
```

The page itself is drawn from `frontpage.html` (kept in this repository for
reference) and rendered once to `entry.png` with headless Chromium; the entry
program only ships the finished image.

## License

MIT — see [LICENSE](LICENSE).
