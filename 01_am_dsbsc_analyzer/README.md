# AM vs. DSB-SC Spectral & Demodulation Analyzer

A Python DSP simulation demonstrating frequency translation, sideband generation, power efficiency, and coherent demodulation over an AWGN channel.

## Key Engineering Observations
1. **Carrier Power Trade-off:** Standard AM wastes significant transmitter power in the unmodulated 400 Hz carrier spike, whereas DSB-SC suppresses the carrier to concentrate power in the Upper and Lower Sidebands (360/385 Hz and 415/440 Hz).
2. **Coherent Recovery & Filtering:** Multiplying the received DSB-SC signal by a synchronized local oscillator followed by a 5th-order Butterworth low-pass filter (`cutoff = 80 Hz`) recovers the baseband message under 15 dB SNR AWGN noise.
3. **Filter Group Delay:** The demodulated waveform exhibits a predictable phase/time lag relative to the original baseband signal due to the IIR Butterworth filter's group delay.

## Simulation Results
![AM vs DSB-SC Results](am_dsbsc_results.png)

## How to Run
```bash
python3 am_dsbsc_analyzer.py
```
