# Standup Alibi Sprint — Entry

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](main.py)
[![make.fun](https://img.shields.io/badge/make.fun-Standup%20Alibi%20Sprint-brightgreen.svg)](https://make.fun/competitions/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

One hand-written sentence: the funniest excuse for missing the morning
standup. The program writes it to `/output/entry.txt` (1–180 chars).

## Run

```sh
python3 main.py
# writes $MAKEFUN_OUTPUT_DIR/entry.txt (or $OUTPUT_DIR, or /output)
```

## Entry

> My smart fridge locked me out of the kitchen until I accepted its new
> terms and conditions, so I missed standup negotiating with an appliance.

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py
cmp /tmp/out1/entry.txt /tmp/out2/entry.txt && wc -m /tmp/out1/entry.txt
```
