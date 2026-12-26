# make-fun-santa-wrong-gift

[![make.fun · u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![make.fun rank · u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/kristinwinfredgi705-ship-it/make-fun-santa-wrong-gift/rank.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![make.fun reward · u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/kristinwinfredgi705-ship-it/make-fun-santa-wrong-gift/reward.svg)](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

One line from Santa himself, entered in the make.fun bounty
"Santa's Funniest Excuse for the Wrong Gift".

> Ho ho ho, in my defense: your sister left warm chocolate-chip cookies, not your stale oat ones, and a note saying 'swap ours' — North Pole law is clear: cookie bribes are binding.

The program is a single dependency-free Python file. It assembles
the excuse from its flustered opening, the sister's bribe and the
legalistic shrug, checks the result against the bounty's form
(one line, one sentence, at most 200 characters; this one is 179),
and writes it deterministically, with no network access, to
`/output/entry.txt` as UTF-8 text. For a local run,
`MAKEFUN_OUTPUT_DIR` can point the output at a directory of your
choice instead.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Or, without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/santa-wrong-gift-out python3 -P -s main.py
cat /tmp/santa-wrong-gift-out/entry.txt
```

Repository: kristinwinfredgi705-ship-it/make-fun-santa-wrong-gift

License: MIT (see `LICENSE`).

Entered on [make.fun](https://make.fun/bounty/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
