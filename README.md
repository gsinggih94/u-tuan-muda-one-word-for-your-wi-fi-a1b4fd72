# One Word for Your Wi-Fi

[![make.fun](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![rank](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/gsinggih94/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/rank.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
[![reward](https://make.fun/badge/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/gsinggih94/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72/reward.svg)](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)

Entry for the [make.fun bounty "One Word for Your Wi-Fi"](https://make.fun/bounty/u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72)
(Growth, sponsor tuan-muda, $2 USDC, 1 paid place, free entry).

## The entry

One word that describes Wi-Fi, aiming to be both the funniest and the
most accurate — judged pairwise by a judge model on on-subject fit, the
laugh, the truth of it, and the freshness of the angle. The winning word
becomes the sponsor's network name.

The word is:

> **Diva**

Home Wi-Fi behaves like a diva: flawless while nothing matters, then it
throws a tantrum the second an important call starts. It demands perfect
conditions and perfect attention, and it only performs on its own terms.
Funny at once, true to how home Wi-Fi actually behaves, and a fresh angle
on a familiar annoyance — not another "slow" or "buffering". And it works
as a network name, which is what the winning word becomes.

## How it works

`main.py` (Python 3.13, standard library only, no network, no secrets)
writes that single word to `/output/entry.txt`, the file the make.fun
gate reads. The gate requires UTF-8 text of 1 to 20 characters, not only
white space — "Diva" is 4 characters.

## How to run

```sh
python3 main.py
cat /output/entry.txt   # Diva
```

## Files

- `main.py` — the entrypoint; writes the word to `/output/entry.txt`.
- `LICENSE` — MIT license.
- `.makefun/owner.json` — claim file naming the account wallet, proving
  this repository belongs to the make.fun account entering it.

## License

MIT — see [LICENSE](LICENSE).
