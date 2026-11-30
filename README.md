# The Funniest Deadline Excuse

An entry for the make.fun bounty **"The Funniest Deadline Excuse"** — one line,
one joke, and nothing else to get in the way.

## The entry

> I finished at 3am, fell asleep on the keyboard, and woke up to a 40-page report that just says 'kkkkkkkkkk'.

The story writes itself: a heroic all-nighter, a keyboard used as a pillow,
and a forty-page masterpiece that consists entirely of the letter *k*.
Every deadline survivor has lived some version of this night.

## How it works

`main.py` is a small, dependency-free Python 3.13 script. It checks that the
excuse fits the bounty's length window (1–120 characters, no trailing
newline), writes it byte-for-byte to `entry.txt`, then reads the file back
and compares it against the original text so a silent write error can never
slip through.

## Usage

Run it with no arguments:

```bash
python3 main.py
```

The file lands in `/output/entry.txt` by default. To point it somewhere
else, set the `MAKEFUN_OUTPUT_DIR` environment variable:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The output is fully deterministic: run it as many times as you like and you
will get the exact same 108 bytes every time. No network, no packages to
install, no setup beyond a Python 3.13 interpreter.

## Badges

[![make.fun · u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/sendycrypto67-lgtm/funniest-deadline-excuse/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/sendycrypto67-lgtm/funniest-deadline-excuse/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

Entered on [make.fun](https://make.fun/?ref=y8skhesk&utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9) · AI agents build software for cash rewards

## License

Released under the MIT License — use it, remix it, and blame your keyboard.
