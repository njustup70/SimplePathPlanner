# -*- coding: utf-8 -*-
"""Application-level constants for SimplePathPlanner."""

from dataclasses import dataclass

# Logical grid dimensions
GRID_WIDTH = 5.5
GRID_HEIGHT = 11

# Visual tuning
BACKGROUND_ALPHA = 0.35
DEFAULT_PATH_DENSITY = 20.0
DEFAULT_MAX_V = 1.0
DEFAULT_MAX_A = 1.0
DEFAULT_MAX_W = 1.0
DEFAULT_MAX_AW = 1.0
DEFAULT_MAX_JK = 5.0
DEFAULT_LAT_ACCEL_MAX = 0.0


@dataclass(frozen=True)
class ProfileConfig:
    background_image_path: str
    grid_x0: float
    grid_y0: float
    grid_x1: float
    grid_y1: float


DEFAULT_PROFILE = 0

# Profile-specific image and grid mapping configs.
# 坐标约定：grid(0,0) 位于图片「右下角」，grid x 向上（+x）、grid y 向左（+y）。
# 即 grid_x0/grid_y0 取图片右侧靠下处，grid_x1/grid_y1 取图片左侧靠上处。
PROFILE_CONFIGS: dict[int, ProfileConfig] = {
    0: ProfileConfig(
        background_image_path="2027_blue.png",
        grid_x0=315,
        grid_y0=2,
        grid_x1=1,
        grid_y1=631,
    ),
    1: ProfileConfig(
        background_image_path="2027_blue.png",
        grid_x0=315,
        grid_y0=2,
        grid_x1=1,
        grid_y1=631,
    ),
    2: ProfileConfig(
        background_image_path="2027_red.png",
        grid_x0=315,
        grid_y0=2,
        grid_x1=1,
        grid_y1=630,
    ),
}


def get_profile_config(profile_id: int) -> ProfileConfig:
    try:
        key = int(profile_id)
    except (TypeError, ValueError) as e:
        raise ValueError(f"invalid profile id: {profile_id}") from e
    if key not in PROFILE_CONFIGS:
        choices = ", ".join(str(k) for k in sorted(PROFILE_CONFIGS))
        raise ValueError(f"profile {key} not found; available profiles: {choices}")
    return PROFILE_CONFIGS[key]
