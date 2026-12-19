# TITAN'26 — Suggested Solutions and Interpretation Notes

These are **sample answers**. Numerical Monte Carlo values can vary with sample size, random seed and software versions. Refer to the CSV for exact values.

## Exercise 1

1. Default data use 500,000 bits at each Eb/N0 value and seed 20261026. Simulated points approach their analytical benchmarks as the number of independent bits increases.
2. At 6 dB, the default AWGN Monte Carlo BER is **0.00244** (theory about **0.002388**), whereas Rayleigh Monte Carlo BER is **0.052598** (theory about **0.052999**). The Rayleigh error rate is about **22 times** larger under this idealized model and common *average* Eb/N0 definition.
3. Reducing bits to 100,000 increases Monte Carlo variability. It also makes rare errors harder to estimate accurately. A zero-error sample does **not** establish a zero true error probability.
4. Fading creates random low instantaneous channel amplitudes; even with perfect channel knowledge, weak fades degrade reliability. Real radio behavior also involves coding, modulation options, correlated channels, multiple antennas, scheduling and packet-level mechanisms.
5. A correct model/test should compare theoretical and numerical quantities under identical assumptions: BPSK, Gaussian noise normalization, Eb/N0 definition and perfect CSI in the Rayleigh case.

## Exercise 2

1. At **I/N = 0 dB**: option A PDR ≈ **99.5%**, option B ≈ **96.4%**; A is better. At **6 dB**: A ≈ **47.4%**, B ≈ **91.2%**; B is better. At **12 dB**: A ≈ **0%** observed, B ≈ **47.1%**; B is better but still unreliable.
2. Option A has higher desired signal strength. Option B has lower desired signal strength but substantially lower assumed interference. Therefore A wins at low I/N, while B wins at sufficiently high I/N.
3. The model selects the higher expected SINR from its known assumptions. This is an ideal selector; real estimation uncertainty and the permitted channel/resource assignment procedures are not represented. Both options may fail at severe interference.
4. Increasing the uncoded packet size from 128 to 256 bits makes it less likely that *all* bits in a packet are correct. In an independent bit-error model, PDR is `(1 - BER) ^ packet_bits`. Therefore larger uncoded packets generally have lower strict all-bits-correct success probability.
5. Important excluded effects: realistic modulation/coding, resource allocation, fading, mobility, obstacles, packet headers, real-world interference structure, collisions, timing deadlines, hardware receiver processing and security authentication.

## Interpreting the simulation output responsibly

The generated figures are results from reproducible **computer models**, not proof that a particular V2X standard or deployed system will behave as shown. The BER plot can be compared with analytical results. The interference plot is a deliberately simplified classroom model and should be described as “V2X-inspired link reliability” rather than “NR-V2X performance”.
