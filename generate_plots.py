"""Utility to generate synthetic sensor data for lab3 plots.

This module provides a single helper function `generate_data(seed)` used by
notebook-to-script conversion. The function returns timestamps and two
sensor arrays matching the shapes/dtypes expected by the lab notebook.
"""

import numpy as np


def generate_data(seed: int):
    """Generate synthetic temperature readings from two sensors and timestamps.

    Parameters
    ----------
    seed : int
        Seed for :func:`numpy.random.default_rng` used to make results reproducible.

    Returns
    -------
    timestamps : numpy.ndarray
        Sorted timestamps uniformly sampled from [0, 10] seconds, shape (200,), dtype float64.
    sensor_a : numpy.ndarray
        Temperature readings from Sensor A sampled from N(25, 3), shape (200,), dtype float64.
    sensor_b : numpy.ndarray
        Temperature readings from Sensor B sampled from N(27, 4.5), shape (200,), dtype float64.

    Notes
    -----
    Arrays are explicitly cast to ``np.float64`` to match the notebook's expectations.
    """
    rng = np.random.default_rng(seed)
    n = 200

    timestamps = rng.uniform(0.0, 10.0, size=n).astype(np.float64)
    timestamps.sort()

    sensor_a = rng.normal(loc=25.0, scale=3.0, size=n).astype(np.float64)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=n).astype(np.float64)

    return timestamps, sensor_a, sensor_b


if __name__ == "__main__":
    ts, a, b = generate_data(2124)
    print("Generated arrays shapes:", ts.shape, a.shape, b.shape)
