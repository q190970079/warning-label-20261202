# One Honest Warning Label for the Human Box

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/q190970079/warning-label-20261202/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/q190970079/warning-label-20261202/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

Every human should ship with a warning printed on the packaging.
This tiny program produces exactly one such warning: a single
plain-text sentence, short enough to fit on the box and honest
enough to sting a little. Running it stores the sentence in
`/output/entry.txt` as UTF-8 bytes with nothing appended after it.

The label stays inside the contest gate: between 1 and 180
characters, no more than 25 words, and never more than one line.
Built-in guards check all three conditions before anything is
written, so a label that breaks the gate fails loudly instead of
slipping through.

Source home: https://github.com/q190970079/warning-label-20261202

## Running the program

```sh
python3 ./main.py
wc -c /output/entry.txt
```

The byte count should read 98, matching the label the program
writes. Running the program twice produces the same bytes both
times; there is no randomness, no clock reading, and no input.

## Licence

Released under the MIT licence; the full text lives in LICENSE.
