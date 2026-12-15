#!/usr/bin/env python3
"""Figure of the five swing profiles (docs/project_notes/2026-12-15_swing_profiles.md).
Run from ros2_ws/src: PYTHONPATH=hexapod_locomotion:hexapod_kinematics python3 ../scripts/plot_swing_profiles.py out.png"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from hexapod_locomotion.trajectory import SWING_PROFILES, vector_foot_trajectory
stride, step, duty = 50.0, 30.0, 0.5  # mm, tripod
ink, ink2, grid, blue = "#1f1f1f", "#6b6b6b", "#e6e6e6", "#257de0"
titles = {"matched_quintic": "Matched quintic (ปัจจุบัน)", "rectangular": "Rectangular", "trapezoidal": "Trapezoidal",
          "sinusoidal": "Sinusoidal", "cycloid": "Cycloid", "bezier": "Bézier"}
plt.rcParams.update({"font.family": ["Noto Sans Thai", "DejaVu Sans"], "font.size": 9,
                     "axes.edgecolor": ink2, "axes.labelcolor": ink2, "xtick.color": ink2, "ytick.color": ink2})
fig, axes = plt.subplots(2, 6, figsize=(15.5, 5), sharex="row", sharey="row", constrained_layout=True)
ph = np.linspace(0, 1, 2001)
for col, prof in enumerate(SWING_PROFILES):
    f = np.array([vector_foot_trajectory(p, (stride, 0), step, duty, prof) for p in ph])
    sw = ph >= duty
    a = axes[0, col]
    a.plot(f[~sw, 0], f[~sw, 2], color=ink2, lw=1.5, ls="--")
    a.plot(f[sw, 0], f[sw, 2], color=blue, lw=2)
    a.set_title(titles[prof], color=ink, fontsize=10)
    t = (ph[sw] - duty) / (1 - duty)
    v = np.gradient(f[sw, 0], t)
    b = axes[1, col]
    b.axhline(-stride * (1 - duty) / duty, color=ink2, lw=1, ls="--")
    b.plot(t, v, color=blue, lw=2)
    for ax in (a, b):
        ax.grid(color=grid, lw=0.8); ax.set_axisbelow(True)
        for s in ("top", "right"): ax.spines[s].set_visible(False)
    b.set_xlabel("เวลาในช่วง swing (0–1)")
axes[0, 0].set_ylabel("ความสูงเท้า z (mm)")
axes[1, 0].set_ylabel("ความเร็วเท้าแนวราบ (mm / swing)")
axes[0, 0].text(-25, 2, "stance", color=ink2, fontsize=8)
axes[1, 0].text(0.3, -stride + 12, "ความเร็ว stance", color=ink2, fontsize=8)
fig.suptitle("เส้นทางปลายเท้า (บน) และความเร็วแนวราบช่วง swing (ล่าง): stride 50 mm, ยกเท้า 30 mm, Tripod (duty 0.5)",
             color=ink, fontsize=11)
for a in axes[0]: a.set_xlabel("ตำแหน่งเท้า x (mm)")
import sys
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "swing_profiles.png", dpi=150)
