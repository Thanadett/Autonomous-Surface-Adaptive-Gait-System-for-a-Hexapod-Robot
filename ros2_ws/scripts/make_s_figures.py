#!/usr/bin/env python3
"""IS-PAIR 2027 figure: steepest ramp each gait climbs, per ramp friction (S2 ramp ladder).

    python3 scripts/make_s_figures.py [results/s2_ramp_ladder] [--out results/figures_ispair]

Reads e2_trials.csv of the S2 run (scripts/run_s_series.sh). For each gait x ramp mu the
ladder gives the steepest angle climbed (>= min_success of n) and the first angle that
failed; the true limit lies between them, so each gait is drawn as a dot at the angle
climbed and a bar up to the first failure. The dashed curve is the sliding limit of a
block on the ramp, atan(mu). Writes s2_gait_slope_map.png / .pdf and a csv of the points.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

GAITS = ["tripod", "ripple", "wave"]
# dataviz default categorical slots 1-3 (validated: CVD dE >= 10.6, normal >= 27.4 on white);
# contrast WARN on orange/aqua -> every series is also direct-labelled and has its own marker.
COLOURS = {"tripod": "#257de0", "ripple": "#f47230", "wave": "#00b894"}
MARKERS = {"tripod": "o", "ripple": "s", "wave": "D"}
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"


def ladder_points(rows: list[dict], need: int) -> list[dict]:
    cells: dict = {}
    for r in rows:
        gait, mu, angle = r["condition"].split("_")[0], float(r["surface_mu"]), round(float(r["slope_deg"]), 1)
        cell = cells.setdefault((gait, mu), {}).setdefault(angle, [0, 0])
        cell[0] += str(r["success"]).lower() in ("true", "1")
        cell[1] += 1
    out = []
    for (gait, mu), by_angle in sorted(cells.items()):
        passed = [a for a, (k, m) in by_angle.items() if k >= need]
        failed = [a for a, (k, m) in by_angle.items() if k < need]
        out.append({"gait": gait, "mu": mu, "climbed_deg": max(passed) if passed else None,
                    "first_failed_deg": min(failed) if failed else None,
                    "cells": {f"{a:g}": f"{k}/{m}" for a, (k, m) in sorted(by_angle.items())}})
    return out


def plot(points: list[dict], meta: dict, path: str) -> None:
    mus = sorted({p["mu"] for p in points})
    fig, ax = plt.subplots(figsize=(6.4, 4.2), dpi=200)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(TEXT2)
    ax.tick_params(colors=TEXT2, labelsize=9)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    # sliding limit of a block, atan(mu)
    xs = [mus[0] - 0.08 + i * (mus[-1] - mus[0] + 0.16) / 100 for i in range(101)]
    ax.plot(xs, [math.degrees(math.atan(x)) for x in xs], ls="--", lw=1.2, color=TEXT2, zorder=1)
    ax.text(xs[0], math.degrees(math.atan(xs[0])) - 1.5, "sliding limit atan(μ)", ha="left", va="top",
            fontsize=8, color=TEXT2)
    dodge = {"tripod": -0.035, "ripple": 0.0, "wave": 0.035}
    top = 0.0
    for gait in GAITS:
        pts = [p for p in points if p["gait"] == gait]
        if not pts:
            continue
        xs_g, ys_g = [], []
        for p in pts:
            x = p["mu"] + dodge[gait]
            lo = p["climbed_deg"] if p["climbed_deg"] is not None else 0.0
            hi = p["first_failed_deg"]
            if hi is not None:   # the limit lies in [climbed, first failed)
                ax.plot([x, x], [lo, hi], color=COLOURS[gait], lw=2, solid_capstyle="round", alpha=0.45, zorder=2)
                ax.plot([x - 0.008, x + 0.008], [hi, hi], color=COLOURS[gait], lw=1.5, alpha=0.7, zorder=2)
                top = max(top, hi)
            if p["climbed_deg"] is not None:
                xs_g.append(x)
                ys_g.append(lo)
                top = max(top, lo)
        ax.plot(xs_g, ys_g, ls="none", marker=MARKERS[gait], ms=7, mfc=COLOURS[gait], mec="white", mew=1.5,
                zorder=3, label=gait.capitalize())
        if xs_g:   # direct label at the right-most point
            ax.annotate(gait.capitalize(), (xs_g[-1], ys_g[-1]), xytext=(8, 0), textcoords="offset points",
                        va="center", fontsize=9, color=TEXT)
    ax.set_xticks(mus)
    ax.set_xticklabels([f"{m:g}" for m in mus])
    ax.set_xlim(mus[0] - 0.12, mus[-1] + 0.16)
    ax.set_ylim(0, max(50.0, top + 5))
    ax.set_xlabel("Ramp friction coefficient μ", fontsize=10, color=TEXT)
    ax.set_ylabel("Ramp angle (°)", fontsize=10, color=TEXT)
    ax.legend(frameon=False, fontsize=9, loc="upper left", labelcolor=TEXT)
    n = meta.get("plan", {}).get("n", 3)
    need = meta.get("plan", {}).get("ramp_ladder", {}).get("min_success", 2)
    ax.set_title("Steepest ramp climbed (marker) and first failed angle (bar end)", fontsize=10, color=TEXT,
                 loc="left")
    fig.text(0.01, 0.005, f"Gazebo, real-robot constraints, {meta.get('mass_kg', 4.4):.1f} kg; 5° steps, "
             f"climb = {need}/{n} trials reach {meta.get('distance_m', 0.5)} m uphill;\n"
             "posture control on; 25 mm/s, body 100 mm, step 20 mm", fontsize=6.5, color=TEXT2)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    for ext in ("png", "pdf"):
        fig.savefig(f"{path}.{ext}")
    plt.close(fig)


def _style(ax) -> None:
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(TEXT2)
    ax.tick_params(colors=TEXT2, labelsize=8)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def margin_series(rows: list[dict], mu: float, key: str, scale: float = 1.0) -> dict:
    """Per gait: angle -> mean of `key` over the successful trials at ramp friction mu."""
    out: dict = {}
    for r in rows:
        if float(r["surface_mu"]) != mu or str(r["success"]).lower() not in ("true", "1"):
            continue
        gait, angle = r["condition"].split("_")[0], round(float(r["slope_deg"]), 1)
        out.setdefault(gait, {}).setdefault(angle, []).append(float(r[key]) * scale)
    return {g: {a: sum(v) / len(v) for a, v in sorted(d.items())} for g, d in out.items()}


def tip_angle(series: dict, fit_from: float = 10.0) -> float | None:
    """Angle where a straight-line fit of SSM min (fit_from deg and up) reaches zero."""
    pts = [(a, s) for a, s in series.items() if a >= fit_from]
    if len(pts) < 2:
        return None
    n = len(pts)
    mx, my = sum(a for a, _ in pts) / n, sum(s for _, s in pts) / n
    sxx = sum((a - mx) ** 2 for a, _ in pts)
    slope = sum((a - mx) * (s - my) for a, s in pts) / sxx
    return None if slope >= 0 else mx - my / slope


def plot_margin(rows: list[dict], points: list[dict], meta: dict, path: str, mu: float = 1.0) -> dict:
    """(a) SSM min vs ramp angle per gait, sliding limits atan(mu), SSM trend to zero (tip-over);
    (b) foot slip per stance vs ramp angle. Successful trials at ramp friction `mu`."""
    ssm = margin_series(rows, mu, "ssm_min_m", 1000.0)
    slip = margin_series(rows, mu, "slip_mean_m", 1000.0)
    mus = sorted({p["mu"] for p in points})
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.3), dpi=220, gridspec_kw={"width_ratios": [1.35, 1]})
    for ax in (ax1, ax2):
        _style(ax)
    tips = {}
    # sliding limits, one per tested mu; the ladder's first failed angle is the next 5 deg step
    for m in mus:
        a = math.degrees(math.atan(m))
        ax1.axvline(a, color=TEXT2, ls="--", lw=0.9, zorder=1)
        ax1.text(a - 0.6, 121, f"slides\nμ={m:g}", ha="right", va="top", fontsize=6.5, color=TEXT2)
    for gait in GAITS:
        if gait not in ssm:
            continue
        xs, ys = list(ssm[gait]), list(ssm[gait].values())
        ax1.plot(xs, ys, color=COLOURS[gait], lw=2, marker=MARKERS[gait], ms=5, mfc=COLOURS[gait], mec="white",
                 mew=1.0, zorder=3, label=gait.capitalize())
        tip = tip_angle(ssm[gait])
        tips[gait] = tip
        if tip is not None:   # extrapolated straight-line trend to SSM = 0
            ax1.plot([xs[-1], tip], [ys[-1], 0.0], color=COLOURS[gait], lw=1.2, ls=":", zorder=2)
            ax1.plot([tip], [0.0], marker="|", ms=8, mew=1.5, color=COLOURS[gait], zorder=3)
        sx, sy = list(slip.get(gait, {})), list(slip.get(gait, {}).values())
        ax2.plot(sx, sy, color=COLOURS[gait], lw=2, marker=MARKERS[gait], ms=5, mfc=COLOURS[gait], mec="white",
                 mew=1.0, zorder=3)
    if tips:
        lo, hi = min(t for t in tips.values() if t), max(t for t in tips.values() if t)
        ax1.annotate(f"SSM trend reaches 0\n(tip-over) at {lo:.0f}–{hi:.0f}°", ((lo + hi) / 2, 0.5),
                     xytext=(53, 42), ha="center", va="bottom", fontsize=6.5, color=TEXT2, zorder=4,
                     bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.0},
                     arrowprops={"arrowstyle": "-", "color": TEXT2, "lw": 0.6, "shrinkB": 2})
    ax1.axhline(0, color=TEXT2, lw=0.8)
    ax1.set_xlim(-2, 60)
    ax1.set_ylim(-8, 124)
    ax1.set_xlabel("Ramp angle (°)", fontsize=9, color=TEXT)
    ax1.set_ylabel("Min. static stability margin (mm)", fontsize=9, color=TEXT)
    ax1.set_title(f"(a) Stability margin, μ = {mu:g}", fontsize=9, color=TEXT, loc="left")
    ax1.legend(frameon=False, fontsize=8, loc="lower left", labelcolor=TEXT, bbox_to_anchor=(0.0, 0.08))
    ax2.set_xlim(-2, 47)
    ax2.set_ylim(0, None)
    ax2.set_xlabel("Ramp angle (°)", fontsize=9, color=TEXT)
    ax2.set_ylabel("Foot slip per stance (mm)", fontsize=9, color=TEXT)
    ax2.set_title(f"(b) Foot slip, μ = {mu:g}", fontsize=9, color=TEXT, loc="left")
    for gait in GAITS:   # direct labels at the last climbed angle
        if gait in slip and slip[gait]:
            a, s = list(slip[gait].items())[-1]
            ax2.annotate(gait.capitalize(), (a, s), xytext=(4, {"tripod": 4, "ripple": 6, "wave": -7}[gait]),
                         textcoords="offset points", fontsize=7.5, color=TEXT, va="center")
    n = meta.get("plan", {}).get("n", 3)
    fig.text(0.01, 0.01, f"Gazebo (DART), real-robot constraints: {meta.get('mass_kg', 4.4):.1f} kg, calibrated joint "
             f"ranges, 50 Hz, servo slew 3.3 rad/s. Mean of successful trials (n = {n} per angle), 25 mm/s, "
             "body 100 mm,\nstep 20 mm, posture control on. Every gait failed at the first 5° step above "
             "atan(μ) for μ = 0.5 / 0.8 / 1.0 (30° / 40° / 45°; Wave at 45° could not hold its start pose).\n"
             "SSM vs angle is the same for all μ (±1 mm); dotted: straight-line fit of 10–40° extended to SSM = 0.",
             fontsize=5.8, color=TEXT2)
    fig.tight_layout(rect=(0, 0.095, 1, 1))
    for ext in ("png", "pdf"):
        fig.savefig(f"{path}.{ext}")
    plt.close(fig)
    return tips


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("results", nargs="?", default="results/s2_ramp_ladder")
    parser.add_argument("--out", default="results/figures_ispair")
    args = parser.parse_args()
    with open(os.path.join(args.results, "e2_trials.csv"), encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    meta = {}
    meta_path = os.path.join(args.results, "e2_meta.json")
    if os.path.exists(meta_path):
        with open(meta_path, encoding="utf-8") as handle:
            meta = json.load(handle)
    need = int(meta.get("plan", {}).get("ramp_ladder", {}).get("min_success", 2))
    points = ladder_points(rows, need)
    os.makedirs(args.out, exist_ok=True)
    plot(points, meta, os.path.join(args.out, "s2_gait_slope_map"))
    with open(os.path.join(args.out, "s2_gait_slope_map.csv"), "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["gait", "mu", "climbed_deg", "first_failed_deg", "cells"])
        writer.writeheader()
        for p in points:
            writer.writerow(dict(p, cells=json.dumps(p["cells"])))
    tips = plot_margin(rows, points, meta, os.path.join(args.out, "s2_slope_margin"))
    print("tip-over angle from the SSM trend (mu 1.0):", {g: round(t, 1) for g, t in tips.items() if t})
    for p in points:
        print(f"{p['gait']:6s} mu {p['mu']:.2f}: climbed {p['climbed_deg']}  first failed {p['first_failed_deg']}  {p['cells']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
