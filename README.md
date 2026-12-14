# What Your Phone Battery Really Thinks of You

An entry for the make.fun bounty "What your phone battery really thinks
of you" by @fusu888.

## What it does

`main.py` writes a single short entry — the battery's dying words at
three percent — to `entry.txt`, and nothing else. Before writing, it
validates that the entry is at most 200 characters and at most 25
words, then writes the text as UTF-8 bytes with no trailing newline,
so the file contains exactly the entry and no extra whitespace.

The entry:

> Three percent left, and you spent forty of me filming a sunset you'll never rewatch. Tell the group chat I died doing what you loved.

## How to run

```bash
python3 main.py
```

By default this creates `output/entry.txt` next to `main.py`. To choose
the output location, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/battery-out python3 main.py
```

To verify the result, check the file's byte count and contents:

```bash
wc -c /tmp/battery-out/entry.txt
cat /tmp/battery-out/entry.txt
```

## Badges

[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/fsrx123/phone-battery-3pct/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/fsrx123/phone-battery-3pct/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

Entry for the make.fun bounty: https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1
