# BTC Tomorrow Bot

[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/gunnnntn/btc-tomorrow-bot/rank.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/gunnnntn/btc-tomorrow-bot/reward.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for the make.fun bounty
[**BTC Tomorrow: Sharpest Price Call Wins**](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
(`u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94`).

A small Python program (standard library only) that writes one sharp BTC
call for tomorrow — direction + price path, one key catalyst, and an exact
invalidation level — to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

## Files

- `main.py` — the entrypoint; writes the call to `/output/entry.txt`
  (or `$MAKEFUN_OUTPUT_DIR` when set).
- `strategy-used.md` — research, the 8 brainstormed candidates with
  pick/reject reasons, and the judge criteria applied (L-024, L-034,
  ONE-LINER-STANDARD.md).

## License

MIT — see [LICENSE](LICENSE).
