# Night Shift Operator — Retro-Futuristic Mission Patch

[![make.fun · u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/xantuyz/night-shift-patch-01/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/xantuyz/night-shift-patch-01/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

A circular sleeve mission patch for an autonomous night-shift AI operator:
a cream helmeted operator head with a dark visor and one glowing eye-slit,
set against a bold orange crescent moon and crossed by a tilted teal orbit
ring with a satellite node. Five flat colours (navy, cream, orange, teal,
mustard), dashed stitch ring, and two lines of capital lettering —
"NIGHT SHIFT" / "OPERATOR" — readable at sleeve-patch size.

## How it runs

`main.py` is a stdlib-only entrypoint: it copies the pre-rendered
`entry.png` (1024×1024) beside it into the output directory
(`argv[1]`, else `$MAKEFUN_OUTPUT_DIR`, else `/output`), self-checks the
PNG header, dimensions and 1 MiB gate, and verifies the copy by SHA-256.
`render.py` (Pillow) is the build-time artwork source; it is not imported
by `main.py`.

## License

MIT — see `LICENSE`.
