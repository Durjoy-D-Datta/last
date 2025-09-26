# ASK, FSK, PSK
import numpy as np
import matplotlib.pyplot as plt

bits = input("Enter bit stream (e.g. 10110): ")
bits = [int(b) for b in bits]

N = 1000                   # samples per bit
fc = 5                       # carrier frequency

t = np.linspace(0, len(bits), len(bits)*N, endpoint=False)
b = np.repeat(bits, N)

cr=np.sin(2*np.pi*fc*t)
ask = np.sin(2*np.pi*fc*t) * b
fsk = np.sin(2*np.pi*(2 + b*3) * t)     # f0=2Hz, f1=5Hz
psk = np.sin(2*np.pi*fc*t + np.pi*(b))  # 0 -> 0°, 1 -> 180°

signals = [cr,ask, fsk, psk]
titles = ["CR","ASK", "FSK", "2-PSK (BPSK)"]

fig, axs = plt.subplots(4, 1, figsize=(12, 8), sharex=True)

for ax, sig, title in zip(axs, signals, titles):
    ax.plot(t, sig)
    ax.set_title(title)
    ax.set_ylim(-1.5, 1.5)
    # ax.axhline(0, color="black", lw=0.5, ls="--")

    # bit boundaries + labels
    for i, bit in enumerate(bits):
        ax.axvline(i, color="gray", lw=0.7, ls="--")
        ax.text(i+0.4, 1.2, str(bit), fontsize=10)
    # ax.axvline(len(bits), color="gray", lw=0.7, ls="--")

axs[-1].set_xlabel("Time (bits)")
plt.tight_layout()
plt.show()