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


def plot_scatter(ax, timestamps, sensor_a, sensor_b, *,
                 marker_a='o', marker_b='s', alpha=0.8, label_a='Sensor A', label_b='Sensor B'):
    """Create a time-series scatter plot of two temperature sensors on an Axes.

    This function plots sensor_a and sensor_b against `timestamps` on the
    provided Matplotlib :class:`~matplotlib.axes.Axes` instance. The Axes
    is modified in-place (labels, legend, and grid are updated) and the
    function returns ``None``.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        The axes to draw on. Modified in-place.
    timestamps : numpy.ndarray
        1-D array of time values (seconds), shape (N,), dtype float-like.
    sensor_a : numpy.ndarray
        1-D array of temperature readings for Sensor A, shape (N,), dtype float-like.
    sensor_b : numpy.ndarray
        1-D array of temperature readings for Sensor B, shape (N,), dtype float-like.
    marker_a : str, optional
        Marker style for Sensor A (default: 'o').
    marker_b : str, optional
        Marker style for Sensor B (default: 's').
    alpha : float, optional
        Marker alpha transparency (default: 0.8).
    label_a : str, optional
        Legend label for Sensor A (default: 'Sensor A').
    label_b : str, optional
        Legend label for Sensor B (default: 'Sensor B').

    Returns
    -------
    None

    Notes
    -----
    - Any NaN values in the sensor arrays are ignored for plotting.
    - The function does not call :func:`matplotlib.pyplot.show`; leave that to
      the caller (useful when composing subplots).
    """
    import numpy as _np

    t = _np.asarray(timestamps)
    a = _np.asarray(sensor_a)
    b = _np.asarray(sensor_b)

    # Mask out entries where either timestamp or sensor value is NaN for each series
    mask_a = ~(_np.isnan(t) | _np.isnan(a))
    mask_b = ~(_np.isnan(t) | _np.isnan(b))

    ax.scatter(t[mask_a], a[mask_a], marker=marker_a, alpha=alpha, label=label_a)
    ax.scatter(t[mask_b], b[mask_b], marker=marker_b, alpha=alpha, label=label_b)

    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Temperature (°C)')
    ax.legend()
    ax.grid(alpha=0.25)
    # do not return anything (modify Axes in place)


if __name__ == "__main__":
    ts, a, b = generate_data(2124)
    print("Generated arrays shapes:", ts.shape, a.shape, b.shape)
