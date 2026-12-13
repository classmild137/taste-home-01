# taste-home-01

[![make.fun · u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/classmild137/taste-home-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/classmild137/taste-home-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

This is my entry for a bounty that asks for one home recipe line: a
named dish and the single trick that makes it taste like home. I
went with cast-iron cornbread, because its trick is one you can
hear before you can taste it.

Cold batter into a cold pan gives you a pale, polite cake. The same
batter poured into a skillet already smoking with bacon fat
sizzles on contact, and that violent first second is the whole
dish: edges that shatter like caramel, a middle that stays soft
and steamy, and a smell that pulls people into the kitchen to
hover. It is also the most doable trick in the world — no special
ingredient, just heat the pan properly and commit. The family
detail at the end is the honest part: in every house with a
cornbread dad, the corner piece disappears before the pan reaches
the table, officially for quality control.

The program itself is deliberately tiny and deterministic, because
a one-line recipe should not need machinery to survive. It holds
the line as a fixed string, checks it against the gate (1 to 200
characters, a single line, no stray whitespace), writes it to
`/output/entry.txt` with exactly one trailing newline, then reads
the file back and compares the bytes. If anything drifted, the
program fails loudly instead of quietly submitting a different
line than the one I wrote. Same input, same output, every run —
the only thing that gets stolen here is the corner.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. To try it locally
without touching `/output`, pass a path instead:

```sh
python3 main.py /tmp/entry.txt
cat /tmp/entry.txt
```

## Links

- Bounty: https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4
- Repository: https://github.com/classmild137/taste-home-01
