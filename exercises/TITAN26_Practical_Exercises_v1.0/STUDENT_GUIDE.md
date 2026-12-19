# TITAN'26 Practical Exercises — Student Guide

**Duration:** up to 2 hours (optional workshop practice), or independent study.  
**Tools:** Python, NumPy, Matplotlib. **Level:** Introductory link models with analytical and interpretative extensions.

## Exercise 1 — BER Performance of Coherent BPSK

**Learning goal.** Relate Eb/N0 to bit errors and investigate AWGN versus fading.

**Model.** Independent random bits mapped to BPSK symbols −1 and +1. In AWGN, the receiver detects a symbol using a zero threshold. In Rayleigh, the channel coefficient is independently drawn from a unit-mean-power complex circular Gaussian distribution and perfectly known to the detector. No coding or V2X packet protocol is implemented.

**Steps**

1. Execute `python exercise_01_ber.py` (or `python3` on Linux). Record the seed and bits per data point.
2. Locate the generated plot and CSV. Explain the differences between simulated markers and analytical curves.
3. **Parameter investigation:** run with `--bits 100000`, then with `--bits 500000`. Describe what changes and why.
4. **Higher-level question:** At 6 dB Eb/N0, compare AWGN and Rayleigh BER. Give the order-of-magnitude difference and explain how fading contributes.
5. **Interpretation:** Why does agreement with a theoretical curve help check an implementation? What important features of an actual V2X communication link are excluded?

**Suggested submission:** one graph, a small table with two Eb/N0 values, and 150–250 words explaining assumptions and results.

## Exercise 2 — V2X-Inspired Packet Reliability Under Interference

**Learning goal.** Evaluate how Gaussian interference changes SINR and a simplified uncoded PDR, and when radio-option selection helps.

**Model.** Two hypothetical radio-resource options with different received desired signal levels and interference conditions. The intended signal is coherent BPSK; noise and interference are independent Gaussian random processes. Option B has 4 dB lower desired signal power and 12 dB lower interference power relative to A. A packet is received only if **all 128 uncoded bits** are decoded correctly. No channel code, retransmission, traffic dynamics or NR-V2X resource-selection standard is modeled.

**Steps**

1. Execute `python exercise_02_interference.py`. Open the PDR and SINR figures and the CSV.
2. Compare PDR at I/N = 0, 6 and 12 dB for option A and option B. Which option is better in each case?
3. Explain why choosing the option with the higher modeled SINR helps in some regions but does not guarantee delivery at severe interference.
4. **Parameter investigation:** run `python exercise_02_interference.py --packet-bits 256`. How does the packet-level success criterion affect the PDR, with the same interference assumptions?
5. **Higher-level question:** Identify two phenomena absent from this model that could affect real V2X packet reception. Explain why the figures should not be labeled as NR-V2X field measurements.

**Suggested submission:** both graphs, a brief parameter comparison, and 150–250 words on results, assumptions and limitations.

## Wrap-up questions

- Why should we clearly distinguish SNR, SINR, Eb/N0, BER and PDR?
- What is the value of keeping random seeds and configuration settings fixed?
- How would you avoid overclaiming results from a simplified classroom model?
