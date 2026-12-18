"""Terrain half of TerrainFeatures from one depth point cloud (AI pipeline, 18 Dec 2026).

Pure numpy, no ROS: unit-tested and identical in Gazebo and on the RPi 5.

  1. points (camera_link) -> base_link with the camera extrinsic (from TF)
  2. -> gravity-aligned base frame with the IMU attitude estimate (roll, pitch), so a
     slope reads as a slope even when the body is tilted on it
  3. crop to the region of interest ahead of the robot (where the next steps land)
  4. RANSAC plane fit + least-squares refit on the inliers
  5. slope_pitch = atan(dz/dx) (> 0: rising ahead), slope_roll = atan(dz/dy) (> 0: rising
     to the left); roughness = RMS of the residuals (clipped at +-clip_m so a single
     obstacle does not dominate); max_step_height = largest height jump between
     neighbouring elevation-grid cells (residual median per cell) - an obstacle edge or a
     step reads as its height.

The camera cannot see friction: nothing here tells mu apart (see the pipeline notes).
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class TerrainConfig:
    x_min_m: float = 0.15          # ROI ahead of base_link, gravity-aligned base frame
    x_max_m: float = 0.80
    half_width_m: float = 0.25
    max_points: int = 6000         # random subsample for the fit (RPi 5 budget)
    ransac_iterations: int = 60
    inlier_m: float = 0.008
    min_points: int = 200
    clip_m: float = 0.10
    cell_m: float = 0.04
    min_cell_points: int = 6


def rot_x(a: float) -> np.ndarray:
    c, s = math.cos(a), math.sin(a)
    return np.array(((1.0, 0.0, 0.0), (0.0, c, -s), (0.0, s, c)))


def rot_y(a: float) -> np.ndarray:
    c, s = math.cos(a), math.sin(a)
    return np.array(((c, 0.0, s), (0.0, 1.0, 0.0), (-s, 0.0, c)))


def level_rotation(roll: float, pitch: float) -> np.ndarray:
    """Body -> gravity-aligned (yaw kept) frame for a body at (roll, pitch), REP-103."""
    return rot_y(pitch) @ rot_x(roll)


def fit_plane(points: np.ndarray, cfg: TerrainConfig, rng: np.random.Generator):
    """z = a x + b y + c by RANSAC (3-point samples) + least squares on the inliers.
    Returns (a, b, c, inlier_mask) or None."""
    n = len(points)
    if n < cfg.min_points:
        return None
    best, best_count = None, -1
    xyz1 = np.column_stack((points[:, 0], points[:, 1], np.ones(n)))
    for _ in range(cfg.ransac_iterations):
        idx = rng.choice(n, 3, replace=False)
        try:
            coef = np.linalg.solve(xyz1[idx], points[idx, 2])
        except np.linalg.LinAlgError:
            continue
        inliers = np.abs(xyz1 @ coef - points[:, 2]) < cfg.inlier_m
        count = int(inliers.sum())
        if count > best_count:
            best, best_count = inliers, count
    if best is None or best_count < cfg.min_points // 2:
        return None
    coef, *_ = np.linalg.lstsq(xyz1[best], points[best, 2], rcond=None)
    inliers = np.abs(xyz1 @ coef - points[:, 2]) < cfg.inlier_m
    return float(coef[0]), float(coef[1]), float(coef[2]), inliers


def max_step(points: np.ndarray, residual: np.ndarray, cfg: TerrainConfig) -> float:
    """Largest |height difference| between 4-neighbouring cells of the residual grid."""
    ix = np.floor((points[:, 0] - cfg.x_min_m) / cfg.cell_m).astype(int)
    iy = np.floor((points[:, 1] + cfg.half_width_m) / cfg.cell_m).astype(int)
    nx = int(math.ceil((cfg.x_max_m - cfg.x_min_m) / cfg.cell_m))
    ny = int(math.ceil(2 * cfg.half_width_m / cfg.cell_m))
    ok = (ix >= 0) & (ix < nx) & (iy >= 0) & (iy < ny)
    grid = np.full((nx, ny), np.nan)
    keys = ix[ok] * ny + iy[ok]
    res = residual[ok]
    order = np.argsort(keys, kind="stable")
    keys, res = keys[order], res[order]
    bounds = np.flatnonzero(np.diff(keys)) + 1
    for chunk_keys, chunk in zip(np.split(keys, bounds), np.split(res, bounds)):
        if len(chunk) >= cfg.min_cell_points:
            grid.flat[chunk_keys[0]] = np.median(chunk)
    jumps = [np.abs(np.diff(grid, axis=0)), np.abs(np.diff(grid, axis=1))]
    values = np.concatenate([j[np.isfinite(j)] for j in jumps])
    return float(values.max()) if values.size else math.nan


def terrain_features(points_cam: np.ndarray, cam_to_base: tuple, roll: float, pitch: float,
                     cfg: TerrainConfig = TerrainConfig(), rng: np.random.Generator | None = None) -> dict:
    """points_cam (n, 3) in camera_link; cam_to_base = (R 3x3, t 3) of camera_link in base_link.
    Returns slope_pitch_rad, slope_roll_rad, roughness_m, max_step_height_m, n_points, valid."""
    rng = rng if rng is not None else np.random.default_rng(0)
    out = {"slope_pitch_rad": math.nan, "slope_roll_rad": math.nan, "roughness_m": math.nan,
           "max_step_height_m": math.nan, "n_points": 0, "inlier_frac": math.nan, "valid": False}
    pts = np.asarray(points_cam, dtype=float).reshape(-1, 3)
    pts = pts[np.all(np.isfinite(pts), axis=1)]
    if len(pts) == 0:
        return out
    R, t = cam_to_base
    level = level_rotation(roll if math.isfinite(roll) else 0.0, pitch if math.isfinite(pitch) else 0.0)
    pts = (pts @ (level @ np.asarray(R)).T) + level @ np.asarray(t)
    roi = ((pts[:, 0] >= cfg.x_min_m) & (pts[:, 0] <= cfg.x_max_m) & (np.abs(pts[:, 1]) <= cfg.half_width_m))
    pts = pts[roi]
    if len(pts) > cfg.max_points:
        pts = pts[rng.choice(len(pts), cfg.max_points, replace=False)]
    out["n_points"] = int(len(pts))
    fit = fit_plane(pts, cfg, rng)
    if fit is None:
        return out
    a, b, c, inliers = fit
    # residual along the vertical, scaled to the plane normal
    residual = (pts[:, 2] - (a * pts[:, 0] + b * pts[:, 1] + c)) / math.sqrt(1.0 + a * a + b * b)
    clipped = np.clip(residual, -cfg.clip_m, cfg.clip_m)
    out.update(slope_pitch_rad=math.atan(a), slope_roll_rad=math.atan(b),
               roughness_m=float(np.sqrt(np.mean(clipped ** 2))),
               max_step_height_m=max_step(pts, residual, cfg),
               inlier_frac=float(inliers.mean()), valid=True)
    return out


def add_depth_noise(points_cam: np.ndarray, rng: np.random.Generator, sigma0_m: float = 0.001,
                    k_per_m: float = 0.002) -> np.ndarray:
    """D435i-like range noise for simulated clouds: sigma = sigma0 + k * range^2 along the ray."""
    pts = np.asarray(points_cam, dtype=float)
    rng_m = np.linalg.norm(pts, axis=1, keepdims=True)
    sigma = sigma0_m + k_per_m * rng_m ** 2
    scale = 1.0 + rng.standard_normal(rng_m.shape) * sigma / np.maximum(rng_m, 1e-6)
    return pts * scale
