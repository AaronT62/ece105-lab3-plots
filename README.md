# Lab 3 Sensor Plots

Overview
--------
This repository contains utilities used to generate and visualize synthetic sensor data for ECE105 lab 3. The primary script is `generate_plots.py`, which provides a reproducible data generator (`generate_data(seed)`) and a helper to plot two temperature sensors on a provided Matplotlib Axes (`plot_scatter`). The module is also runnable as a small demo (prints array shapes).

Requirements
------------
- A conda environment named `ece105` (or another env you prefer).
- Python with NumPy and Matplotlib.

Installation
------------
1. Activate the course environment:

   ```bash
   conda activate ece105
   ```

2. Install dependencies with conda or mamba (choose one):

   ```bash
   conda install numpy matplotlib
   # or, if you use mamba
   mamba install numpy matplotlib
   ```

Usage
-----
- Run the module as a script (quick demo):

  ```bash
  python generate_plots.py
  ```

  This will call `generate_data(2124)` and print the shapes of the generated arrays.

- Import functions from the module in your own script or notebook:

  ```python
  from generate_plots import generate_data, plot_scatter
  import matplotlib.pyplot as plt

  timestamps, a, b = generate_data(seed=2124)
  fig, ax = plt.subplots()
  plot_scatter(ax, timestamps, a, b)
  plt.show()
  ```

What the script does / Output files
----------------------------------
- `generate_data(seed)` returns three NumPy arrays:
  - `timestamps` — (200,) float64, sorted values in [0, 10]
  - `sensor_a` — (200,) float64, samples from N(25, 3)
  - `sensor_b` — (200,) float64, samples from N(27, 4.5)
- `plot_scatter(ax, timestamps, sensor_a, sensor_b, ...)` draws two scatter series on the provided Matplotlib Axes.
- By default the script does not save files to disk. If you want PNG/PDF outputs, call Matplotlib's `Figure.savefig()` after plotting.

Testing / Demo
--------------
Run `python generate_plots.py` to exercise the data generator and check shapes. For visual verification, import the module from a notebook and call `plot_scatter` as shown above.

AI tools used and disclosure
---------------------------
this lab was completed with assistance from GitHub Copilot and ChatGPT. AI tools were used to generate initial code based on intent comments and prompts. All generated code was reviewed, simplified, and verified  before being included in the final submission.

License and Contact
-------------------
This repository contains course materials. For questions, contact the course instructor or maintainers.
