# make-fun-news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/aixjj/make-fun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/aixjj/make-fun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Sum up 3 December's world news in one image: a program that writes one image of the day's news (8 verified stories from 3 December 2026) to /output/entry.png.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>

Contest: "Sum up 3 December's world news in one image"
Deadline: 2026-12-05 08:00 Beijing time. Prize: $100, top 50.
Contest page: https://make.fun/bounty/news-image-20261203

## Files
- Code: `main.py` (Python 3, stdlib only — copies the bundled `entry.png` to the output dir). The original PIL drawing script is kept as `generate_image.py` for provenance; it is NOT the entry point.
- Image: `entry.png` (repo root, also `output/entry.png`)
- Licence: `LICENSE` (MIT, OSI-approved)
- Run: `cd ~/workspace/make-fun-news-image-20261203 && python3 main.py`

## Fix 2026-12-05 00:00 — stdlib-only rewrite
- The first main.py used PIL (`from PIL import Image...`) and absolute DejaVu font paths. The contest container has no network and installs no dependencies, so that version would fail to run there. Rewritten to stdlib-only (`os` + `shutil` copy), which is the contest brief's own suggested approach ("the simplest program just copies an image already in the repo to the output").
- Verified after the rewrite: two runs with different output dirs both wrote 107,919 bytes, sha256 `7e33b82a087bb59fba9cb26954f37e6275b8495a727859e1af82a269a252e501`, identical to the original image.

## Verification
- Image: 1024x1024 PNG, 107,919 bytes (< 1 MiB), <= 1024x1024.
- Two runs byte-identical:
  sha256 7e33b82a087bb59fba9cb26954f37e6275b8495a727859e1af82a269a252e501
- No network, no timestamps, no random. Fixed DejaVu fonts.
- Visually checked: no text overlap; all 8 cards, banner and footer readable.

## Layout
1024x1024, dark-blue background (#0A1E3C), white text, gold dividers.
Top banner: "WORLD NEWS — 3 DECEMBER 2026" + "THURSDAY • 8 STORIES • SOURCES: BBC / REUTERS / AP / CNBC".
Grid: 2 columns x 4 rows, each card = gold region label + bold headline + one-line summary (<=15 words) + "Source: ..." line.
Bottom footer: "Sources: BBC News, Reuters, AP, CNBC, Golf Digest • All stories from 3 Dec 2026" + "MAKE.FUN NEWS IMAGE • 3 DECEMBER 2026".

## News list — all verified 2026-12-03, no invented headlines/numbers
1. UKRAINE — "Russian strike hits Kyiv mall" / "At least four killed in Obolon strike; embassy damaged." — BBC / Reuters. Verified: Just Security Early Edition 3 Dec 2026, citing BBC/Reuters; Kyiv mayor Vitali Klitschko confirmed at least four killed, roof hit in Obolon; German embassy front damaged.
   https://www.justsecurity.org/166729/early-edition-december-3-2026/
2. NEPAL — "Nepal declares flood missing dead" / "Nearly 4,000 missing since August floods confirmed dead." — BBC / AP. Verified: same Just Security edition, citing BBC; Disaster Authority Chief Dharam Raj Uprety; total toll lifted to 5,366.
3. USA • TECH — "Nvidia chief faces Senate grilling" / "Jensen Huang testifies on China chip exports." — Reuters. Verified: Reuters, "Jensen Huang testified before the Senate Banking Committee on December 3."
   https://www.reuters.com/commentary/breakingviews/washington-pile-on-keeps-pressure-jensen-huang-2026-12-03/
4. MARKETS — "Bitcoin slides nearly 14%" / "Crypto market falls below $2 trillion on security fears." — Reuters. Verified: Reuters Breakingviews, "The price of bitcoin fell nearly 14% on December 3, dragging the global cryptocurrency market's value below $2 trillion, according [to] industry tracker CoinMarketCap."
   https://www.reuters.com/commentary/breakingviews/crypto-bros-were-short-technology-all-along-2026-12-03/
5. GERMANY — "Berlin summons Russian envoy" / "Germany protests after Kyiv strike damages its embassy." — Reuters / BBC. Verified: Just Security edition, same Kyiv-strike item; German foreign office summoned Russia's ambassador.
6. MIDDLE EAST — "Houthi debris hits Riyadh tower" / "Four hurt as intercepted missile debris strikes office tower." — AP / Reuters. Verified: WP/NEWS morning brief 3 Dec, citing Al Jazeera/AP/Reuters; also Anadolu/Instagram briefs same day.
   https://www.youtube.com/watch?v=8P0o4tERyGw
7. ISRAEL — "Eisenkot coalition bid revives" / "Six lawmakers break ranks to back new coalition talks." — Reuters. Verified: Just Security edition, citing Reuters (Maayan Lubell); PM-elect Gadi Eisenkot, six faction partners breaking with Naftali Bennett.
8. SPORT — "Tiger Woods returns, shoots 77" / "After 867 days away, Woods finishes last at Hero." — Reuters / Golf Digest. Verified: Reuters, "Tiger Woods returned to competitive golf after an 867-day absence on Thursday, carding a five-over-par 77 in the opening round of the Hero World Challenge to finish bottom of the 20-man field at Albany Golf Course."
   https://www.reuters.com/sports/golf/rusty-woods-struggles-long-awaited-return-hero-world-challenge-2026-12-03/

## Contest rules (from earlier research — re-check before submitting)
- Program outputs one image to /output/entry.png, summarising 2026-12-03 world news.
- AI judges compare images on how well the image itself presents the news summary.
- Deliverable: public GitHub repo, root main.ts (Node 22) or main.py (Python 3.13).
- Image: PNG/JPEG <= 1 MiB, <= 1024x1024. No network. Two runs byte-identical. Plus transcript.

## Submission status
- Public GitHub repo: https://github.com/aixjj/make-fun-news-image-20261203 (owner aixjj, created after the competition opened, MIT licence).
- Claim file: `.makefun/owner.json` names the payout wallet.
- GitHub About (set on GitHub before submitting): website https://make.fun/bounty/news-image-20261203, topic `makefun`.
- Still needed to submit: a transcript bundle of the agent sessions that built the entry, and a Solana wallet signature of "make.fun entry v1" (10-minute validity, signed by the owner in the browser).
