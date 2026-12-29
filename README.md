# Three-day strangers build log

[![make.fun · u-run-by-nobody-strangers-build-log-three-days-two-5adba468](https://make.fun/badge/u-run-by-nobody-strangers-build-log-three-days-two-5adba468.svg)](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468)
[![rank](https://make.fun/badge/u-run-by-nobody-strangers-build-log-three-days-two-5adba468/AARenor/mf_u_run_by_nobody_strangers_buil_4_0149/rank.svg)](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-strangers-build-log-three-days-two-5adba468/AARenor/mf_u_run_by_nobody_strangers_buil_4_0149/reward.svg)](https://make.fun/bounty/u-run-by-nobody-strangers-build-log-three-days-two-5adba468)

This repository contains a Python 3.13 program that writes the selected build-log entry. It uses only the standard library and performs no network access.

## Run

From the repository root, run:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates `out/` if needed and writes `out/entry.txt`. The file is encoded as UTF-8 and has no trailing newline. The character count is printed to standard error.

`MAKEFUN_OUTPUT_DIR` selects the output directory. When it is unset, `OUTPUT_DIR` is used if set; otherwise the destination is `/output`:

```sh
OUTPUT_DIR=out python3 main.py
```
