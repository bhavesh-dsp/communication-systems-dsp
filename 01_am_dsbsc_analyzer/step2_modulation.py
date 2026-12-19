import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, lfilter

# 1. Simulation Parameters
fs = 4000          # Sampling frequency (Hz)
T = 1.0            # Duration (seconds)
t = np.linspace(0, T, int(fs * T), endpoint=False)

# 2. Message Signal m(t): Two-tone baseband signal (15 Hz + 40 Hz)
m = 0.6 * np.cos(2 * np.pi * 15 * t) + 0.4 * np.cos(2 * np.pi * 40 * t)
m = m / np.max(np.abs(m))

# 3. Carrier Signal
fc = 400           # Carrier frequency (Hz)
carrier = np.cos(2 * np.pi * fc * t)

# 4. Modulation
mu = 0.8
s_am = (1 + mu * m) * carrier
s_dsbsc = m * carrier

# 5. Add AWGN Noise at 15 dB SNR
def add_awgn(signal, snr_db):
    sig_power = np.mean(signal ** 2)
    noise_power = sig_power / (10 ** (snr_db / 10))
    noise = np.sqrt(noise_power) * np.random.randn(len(signal))
    return signal + noise

rx_am = add_awgn(s_am, snr_db=15)
rx_dsbsc = add_awgn(s_dsbsc, snr_db=15)

# 6. Coherent Demodulation
def lowpass_filter(data, cutoff, fs, order=5):
    b, a = butter(order, cutoff / (0.5 * fs), btype='low')
    return lfilter(b, a, data)

demod_dsbsc = lowpass_filter(rx_dsbsc * 2 * carrier, cutoff=80, fs=fs)

# 7. Compute Single-Sided FFT Spectra
def get_spectrum(sig, fs):
    N = len(sig)
    freqs = np.fft.rfftfreq(N, 1/fs)
    mag = np.abs(np.fft.rfft(sig)) / N * 2
    return freqs, mag

f_am, spec_am = get_spectrum(rx_am, fs)
f_dsb, spec_dsb = get_spectrum(rx_dsbsc, fs)

# 8. Visualization
fig, axs = plt.subplots(3, 1, figsize=(10, 8))
plt.subplots_adjust(hspace=0.45)

axs[0].plot(f_am, spec_am, color='tab:blue')
axs[0].set_xlim(250, 550)
axs[0].set_title("Standard AM Spectrum (Carrier Spike at 400 Hz + LSB & USB)")
axs[0].set_xlabel("Frequency (Hz)")
axs[0].set_ylabel("Amplitude")
axs[0].grid(True)

axs[1].plot(f_dsb, spec_dsb, color='tab:green')
axs[1].set_xlim(250, 550)
axs[1].set_title("DSB-SC Spectrum (Suppressed Carrier at 400 Hz, Sidebands at 360/385 & 415/440 Hz)")
axs[1].set_xlabel("Frequency (Hz)")
axs[1].set_ylabel("Amplitude")
axs[1].grid(True)

axs[2].plot(t[:600], m[:600], label="Original Message m(t)", linewidth=2)
axs[2].plot(t[:600], demod_dsbsc[:600], '--', label="Recovered DSB-SC Signal", color='tab:red')
axs[2].set_title("Time Domain: Original vs. Coherently Demodulated Signal")
axs[2].set_xlabel("Time (s)")
axs[2].set_ylabel("Amplitude")
axs[2].legend()
axs[2].grid(True)

plt.show()

