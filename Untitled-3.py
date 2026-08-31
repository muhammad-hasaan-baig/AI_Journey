import matplotlib.pyplot as plt
import numpy as np

# Frequency values (Hz)
freq = np.array([10, 100, 1000, 2000, 5000, 8000, 10000, 20000, 50000, 100000])

# Measured output voltages (mV) with 50 mV input
Vo_mV = np.array([462, 462, 462, 460, 440, 380, 320, 118, 31.5, 16.5])
Vin_mV = 50.0

# Calculate linear gain and correct dB gain
gain_linear = Vo_mV / Vin_mV
gain_dB = 20 * np.log10(gain_linear)

# Plotting Bode Magnitude Response
plt.figure(figsize=(9, 5))
plt.semilogx(freq, gain_dB, "ro-", linewidth=2, markersize=6, label="Measured Data")
plt.grid(True, which="both", ls="--", alpha=0.7)
plt.title("2nd-Order Low-Pass Filter Frequency Response (Bode Plot)", fontsize=12)
plt.xlabel("Frequency (Hz)", fontsize=11)
plt.ylabel("Voltage Gain $A_{dB}$ (dB)", fontsize=11)
plt.axhline(
    y=19.31 - 3, color="b", linestyle=":", label="-3 dB Cutoff Level (16.3 dB)"
)

# Annotate key regions
plt.annotate(
    "Passband (~19.3 dB)",
    xy=(100, 19.3),
    xytext=(20, 21.5),
    arrowprops=dict(facecolor="black", shrink=0.05, width=1, headwidth=5),
)
plt.annotate(
    "$f_c \\approx 10.6$ kHz",
    xy=(10000, 16.1),
    xytext=(12000, 10),
    arrowprops=dict(facecolor="blue", shrink=0.05, width=1, headwidth=5),
)

plt.legend()
plt.tight_layout()
plt.show()