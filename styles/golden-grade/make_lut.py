#!/usr/bin/env python3
"""Golden cinematic grade (owner's Power Vimix 'kam bakre' reel): creamy whites, golden mids, deep blacks, true blue.
    python3 make_lut.py out.cube"""
import sys
import numpy as np
N = 33
g = np.linspace(0, 1, N)
b, gr, r = np.meshgrid(g, g, g, indexing="ij")          # red varies fastest in .cube
c = np.stack([r, gr, b], -1).reshape(-1, 3)
# violet print -> true royal blue
violet = np.clip((c[:, 2] - c[:, 1]) * 2.5, 0, 1) * np.clip((c[:, 2] - c[:, 0]) * 4 + .3, 0, 1)
c[:, 0] -= violet * .75 * np.clip(c[:, 0] - c[:, 1], 0, 1)
c[:, 0] -= violet * .06
c[:, 1] += violet * .035
# film curve on luma: deep blacks, highlights rolled off
c = np.clip(c, 0, 1)
Y = c @ [.2126, .7152, .0722]
y2 = np.interp(Y, [0, .08, .22, .45, .7, .88, 1], [0, .035, .13, .335, .575, .755, .85])
c = c * (y2 / np.maximum(Y, 1e-4))[:, None]
# saturation, then golden split tone (strongest in mids, light in highlights, none in blacks or blues)
Y = y2[:, None]
c = Y + (c - Y) * 1.09
mid = np.exp(-((y2 - .38) / .22) ** 2)
hi = np.clip((y2 - .5) / .25, 0, 1)
keep = 1 - .75 * violet
c += (mid * keep)[:, None] * np.array([.050, .016, -.066]) + (hi * keep)[:, None] * np.array([.018, .006, -.030])
c = np.clip(c, 0, 1)
with open(sys.argv[1], "w") as f:
    f.write(f"LUT_3D_SIZE {N}\n")
    f.writelines("%.6f %.6f %.6f\n" % tuple(x) for x in c)
