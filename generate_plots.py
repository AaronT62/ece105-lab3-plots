"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""
# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.
import numpy as np
import matplotlib.pyplot as plt
def generate_data(seed):
    """Generate synthetic temperature sensor readings.

    Parameters
    ----------
    seed : int
        Random number generator seed for reproducibility.

    Returns
    -------
    sensor_a : numpy.ndarray
        Temperature readings from sensor A in Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Temperature readings from sensor B in Celsius, shape (200,).
    timestamps : numpy.ndarray
        Measurement timestamps in seconds, shape (200,).
    """
    rng = np.random.default_rng(seed=seed)
    sensor_a = rng.normal(loc=25.0, scale=3.0, size=200)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=200)
    timestamps = rng.uniform(low=0.0, high=10.0, size=200)
    return sensor_a, sensor_b, timestamps

# Create plot_scatter(sensor_a, sensor_b, timestamps, ax) that draws
# the scatter plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.
def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """Draw a scatter plot of sensor readings versus time.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Temperature readings from sensor A in Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Temperature readings from sensor B in Celsius, shape (200,).
    timestamps : numpy.ndarray
        Measurement timestamps in seconds, shape (200,).
    ax : matplotlib.axes.Axes
        Axes object to modify in place.

    Returns
    -------
    None
    """
    ax.scatter(timestamps, sensor_a, color="blue", label="Sensor A")
    ax.scatter(timestamps, sensor_b, color="orange", label="Sensor B")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Temperature (°C)")
    ax.set_title("Sensor Readings vs Time")
    ax.legend()

    # Create plot_histogram(sensor_a, sensor_b, ax) that draws
# the histogram from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.

def plot_histogram(sensor_a, sensor_b, ax):
    """Draw overlaid histograms of the two sensor distributions.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Temperature readings from sensor A in Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Temperature readings from sensor B in Celsius, shape (200,).
    ax : matplotlib.axes.Axes
        Axes object to modify in place.

    Returns
    -------
    None
    """
    ax.hist(sensor_a, bins=30, alpha=0.5, label="Sensor A")
    ax.hist(sensor_b, bins=30, alpha=0.5, label="Sensor B")
    ax.axvline(sensor_a.mean(), color="blue", linestyle="dashed", label="Sensor A Mean")
    ax.axvline(sensor_b.mean(), color="orange", linestyle="dashed", label="Sensor B Mean")
    ax.set_xlabel("Temperature (°C)")
    ax.set_ylabel("Frequency")
    ax.set_title("Temperature Distributions of Sensor A and Sensor B")
    ax.legend()


# Create plot_boxplot(sensor_a, sensor_b, ax) that draws
# the box plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.

def plot_boxplot(sensor_a, sensor_b, ax):
    """Draw side-by-side box plots for the two sensor distributions.

    Parameters
    ----------
    sensor_a : numpy.ndarray
        Temperature readings from sensor A in Celsius, shape (200,).
    sensor_b : numpy.ndarray
        Temperature readings from sensor B in Celsius, shape (200,).
    ax : matplotlib.axes.Axes
        Axes object to modify in place.

    Returns
    -------
    None
    """
    ax.boxplot([sensor_a, sensor_b], labels=["Sensor A", "Sensor B"])
    overall_mean = np.concatenate((sensor_a, sensor_b)).mean()
    ax.axhline(overall_mean, color="red", linestyle="dashed", label="Overall Mean")
    ax.set_ylabel("Temperature (deg C)")
    ax.set_title("Comparison of Sensor Temperature Distributions")
    ax.legend()
    # Create main() that generates data, creates a 1x3 subplot figure,
# calls each plot function, adjusts layout, and saves as sensor_analysis.png
# at 150 DPI with tight bounding box.

def main():
    """Generate data, create plots, and save the figure.

    Parameters
    ----------
    None

    Returns
    -------
    None
    """
    seed = 2124  # replace with your last 4 Drexel ID digits
    sensor_a, sensor_b, timestamps = generate_data(seed)

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    plot_scatter(sensor_a, sensor_b, timestamps, axes[0])
    plot_histogram(sensor_a, sensor_b, axes[1])
    plot_boxplot(sensor_a, sensor_b, axes[2])

    fig.tight_layout()
    fig.savefig("sensor_analysis.png", dpi=150, bbox_inches="tight")


if __name__ == "__main__":
    main()