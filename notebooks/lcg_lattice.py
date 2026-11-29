import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

from mc.rng import lcg

Path("figures").mkdir(exist_ok=True)

u_lcg = lcg(1, 3, 257, 256)                        # small LCG: a=3, m=257
u_numpy = np.random.default_rng(0).random(256)     # NumPy, same number of points

fig, axes = plt.subplots(1, 2, figsize=(9, 4))
axes[0].scatter(u_lcg[:-1], u_lcg[1:], s=8)
axes[0].set_title("LCG a=3, m=257")
axes[1].scatter(u_numpy[:-1], u_numpy[1:], s=8)
axes[1].set_title("NumPy default_rng")
for ax in axes:
    ax.set_xlabel("u_i")
    ax.set_ylabel("u_(i+1)")
plt.tight_layout()
plt.savefig("figures/lcg_lattice.png", dpi=150)
plt.show()