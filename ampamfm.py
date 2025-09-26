import numpy as np
import matplotlib.pyplot as plt

fs = 2000                     
T = 1                         
t = np.linspace(0, T, fs*T, endpoint=False)

fc = 50                       
fm = 5                        


m = np.sin(2*np.pi*fm*t)                  # message signal
carrier = np.cos(2*np.pi*fc*t)            # carrier

am = (1 + .7*m) * carrier                 # Amplitude Modulation

fm_sig = np.cos(2*np.pi*fc*t + (20/fm)*np.sin(2*np.pi*fm*t))   # Frequency Modulation

pm = np.cos(2*np.pi*fc*t + 10*np.pi*m)          # Phase Modulation (fixed)

signals = [m, carrier, am, fm_sig, pm]
titles = ["Message Signal", "Carrier Signal",
          "AM (Amplitude Modulation)", "FM (Frequency Modulation)",
          "PM (Phase Modulation)"]

fig, axs = plt.subplots(len(signals), 1, figsize=(12, 10), sharex=True)

for ax, sig, tit in zip(axs, signals, titles):
    ax.plot(t, sig)
    ax.set_title(tit)
    ax.set_ylim(-2,2)
    ax.axhline(0, color="gray", ls="--", lw=0.7)

plt.tight_layout()
plt.show()