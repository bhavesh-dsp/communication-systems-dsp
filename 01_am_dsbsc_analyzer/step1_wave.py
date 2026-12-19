import numpy as np                  # Tool for math & creating time arrays
import matplotlib.pyplot as plt     # Tool for drawing graphs (like an oscilloscope)

fs = 500                            # Sampling rate: taking 500 snapshots per second
t = np.linspace(0, 1, fs)           # Create 1 second of time split into 500 points
m = np.cos(2 * np.pi * 5 * t)       # Create a 5 Hz cosine wave (our baseband message)

plt.plot(t, m)                      # Plot time (x-axis) vs amplitude (y-axis)
plt.title("Baseband Signal: 5 Hz Wave")
plt.xlabel("Time (seconds)")
plt.ylabel("Voltage (V)")
plt.grid(True)
plt.show()                          # Open the graph window
