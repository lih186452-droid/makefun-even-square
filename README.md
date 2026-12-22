![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/lih186452-droid/makefun-even-square/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/lih186452-droid/makefun-even-square/reward.svg)
[make.fun bounty](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

# First-to-Pass Even-Square Sum

Run `python3 -P -s main.py` with one `<id>.in` in `MAKEFUN_INPUT_DIR`
(default `/input`) and an existing `MAKEFUN_OUTPUT_DIR` (default `/output`).
The solver writes `<id>.out` with the decimal answer and one LF.

The solver splits the bounded input on whitespace. The last decimal digit
determines parity regardless of sign. Only tokens ending in 0, 2, 4, 6 or 8
need conversion. Python integers preserve every digit through squaring and
addition. An empty sum gives zero. Memory holds the input and its tokens
plus the running arithmetic, with no dictionary of distinct values.

## Local results

Run `python3 -P -s bench.py`. Seed 778 generates the fixtures. Each case uses
temporary directories and checks the output bytes against a modulo-based
integer oracle. Times below are median milliseconds over five subprocesses
after one warm-up, including startup, file I/O and reading back the answer.
Both runs used Python 3.12.3 locally. The grader targets 3.13.

| Case | Integers | Baseline ms | Final ms |
|---|---:|---:|---:|
| Example 1 | 4 | 60.98 | 39.26 |
| Example 2 | 3 | 59.72 | 44.76 |
| Example 3 | 4 | 96.84 | 38.11 |
| Practice | 8 | 64.07 | 40.55 |
| All odd | 250000 | 148.71 | 90.00 |
| 16–30 digits | 100000 | 152.79 | 86.19 |
| Nine evens | 200000 | 124.34 | 77.14 |
| 100–1000 digits | 4000 | 104.11 | 67.27 |
| Small with zeros | 500000 | 260.63 | 232.17 |
| Power-of-two boundaries | 100000 | 123.99 | 92.71 |
| Mixed lengths | 200000 | 205.57 | 161.63 |
| Negative only | 250000 | 164.47 | 119.40 |
| Negative 1000-digit even | 1 | 63.45 | 39.89 |
| Zero and two odds | 3 | 55.04 | 40.80 |
| 30 repeated values | 200000 | 151.48 | 104.99 |
| −25 to 25 | 2000 | 56.27 | 39.11 |
| Distinct | 500000 | 287.22 | 338.00 |
| 1000-digit evens | 4000 | 211.47 | 137.59 |
| Mixed whitespace, no final LF | 4 | 68.55 | 37.98 |

The revision replaced modulo checks with a final-byte test and used
`os` for paths to reduce imports. The extra distinct case regressed
end-to-end, though its in-process median fell from 187.16 to 126.69 ms.
Caching squares took 258.14 ms on distinct values and saved only 6.30 ms
on the 30-value case, so the solver skips caching.
