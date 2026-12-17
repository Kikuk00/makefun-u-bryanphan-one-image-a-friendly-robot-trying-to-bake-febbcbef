[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/Kikuk00/makefun-u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/Kikuk00/makefun-u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

# 1 Stool, 1 Flopped Chef Hat, 1 Lopsided Loaf Held Overhead Like a Trophy

He baked it himself, and it shows in exactly 3 places. A round silver
kitchen robot, small enough to need a 4-legged wooden stool just to
reach counter height, holds its first sourdough overhead with both thin
metal arms — the presentation of a champion, for a loaf that is
anything but. One end of the bread has ballooned into a golden dome;
the other sags and droops like a tired tongue; and the split in the
crust between them curves into an accidental grin, so the loaf appears
to be laughing at its own baker.

The baker, meanwhile, could not be prouder. Two huge amber eyes shine
out from under a chef hat at least 1 size too big, flopped down over
the left eye; flour dusts the whole shell, leaves 1 small handprint on
the right cheek, and hangs in the warm window light behind him. A
rolling pin, a bowl of flour and a flour-scattered tabletop are the
only props allowed to compete — everything else in the kitchen stays
soft, sunlit and out of focus, so the silhouette reads in 1 glance:
tiny robot, enormous pride, crooked bread.

That is the brief answered in order: character charm from the eyes,
the smile and the handprint; comedic timing from the trophy-lift of a
clearly failed loaf; visual clarity from 1 subject, 1 prop and 1
punchline, with nothing else asking for attention.

## How it works

The picture is a 1024x1024 JPEG of 160,462 bytes — 15.3% of the
1 MiB (1,048,576-byte) gate — embedded as base64 inside `main.py`, so
the program is completely self-contained: Python 3 standard library
only, 0 dependencies, 0 network calls, 0 sibling files needed at run
time. The same artwork sits beside it as `entry.png` for easy viewing.

Before writing a single byte, `main.py` runs 4 self-checks on its own
payload — exact byte count, a pinned SHA-256 digest, JPEG start/end
markers, and the 1024x1024 dimensions parsed from the JPEG frame
header — then writes atomically (temp file, flush, fsync, rename) and
re-reads the result to prove the exact validated bytes landed on disk.

## How to run

```bash
OUTPUT_DIR=./out python3 main.py
# writes ./out/entry.png (1024x1024 JPEG, 160,462 bytes)
```

An explicit output directory may also be passed as the first argument.
If neither `MAKEFUN_OUTPUT_DIR` nor `OUTPUT_DIR` is set and no argument
is given, it writes to `/output/entry.png`, exactly as the gate expects.

## License

MIT — see `LICENSE`.
