# Proud of the Lopsided Loaf

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/649431326-commits/robot-bread-image/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/649431326-commits/robot-bread-image/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

A tiny, earnest kitchen robot — flour dusted over its head, cheeks, and
apron, chef hat slipping sideways — proudly holds up its first sourdough:
a hilariously lopsided loaf, bulging on one side and leaning on its tray
like it is about to make a break for it. The robot does not care. To this
little baker, it is perfect.

One square 1024x1024 picture, one clear comic idea: pride in an imperfect
loaf.

![A tiny flour-dusted robot proudly holding a lopsided sourdough loaf](image.png)

The picture is `image.png` (1024x1024 PNG, under 1 MiB); `main.py` checks
its PNG signature and size, then copies it unchanged to the output
directory as `entry.png`.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This copies `image.png` to `out/entry.png`. Without
`MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.png`,
creating the directory if needed. Python 3 standard library only.
