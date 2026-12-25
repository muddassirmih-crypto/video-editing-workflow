#!/usr/bin/env python3
"""Vignette + dark bottom shade, multiplied over the 2160x3840 picture:  python3 make_mask.py out.png"""
import sys
import numpy as np
from PIL import Image
H, W = 3840, 2160
y, x = np.mgrid[0:H, 0:W].astype(np.float32)
y /= H; x /= W
r = np.sqrt(((x - .5) / .75) ** 2 + ((y - .42) / .8) ** 2)
m = 1 - .32 * np.clip((r - .45) / .5, 0, 1) ** 1.5
t = np.clip((y - .67) / .30, 0, 1)
m *= 1 - .78 * t * t * (3 - 2 * t)
m = m * 255 + np.random.default_rng(1).uniform(-.5, .5, m.shape)   # dither: no banding
Image.fromarray(np.clip(m, 0, 255).round().astype("uint8")).convert("RGB").save(sys.argv[1])
