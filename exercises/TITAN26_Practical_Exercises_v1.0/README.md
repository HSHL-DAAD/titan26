# TITAN'26 — Two reproducible Python practical exercises (v1.0)

**Connected and Autonomous Mobility: Communication, Reliability and Security**  
Hochschule Hamm-Lippstadt / Universidade de Brasília / Universidade Federal do Ceará  
DAAD-supported TITAN'26 · Educational simulation package · October 2026

## Scope and scientific limitations

Both scripts are original educational **computer simulations**, not empirical radio measurements. They do **not** implement IEEE 802.11p, LTE-V2X, NR-V2X, network scheduling, packet coding, or a vehicle mobility simulator. Exercise 1 models uncoded coherent BPSK in AWGN and an ideal flat Rayleigh fading channel with perfect channel-state information. Exercise 2 uses uncoded coherent BPSK with Gaussian interference as an *approximation*: no actual interfering RF waveform is constructed, and there is no real attack or standard-specific radio resource selection. A packet succeeds only when all of its 128 bits are correctly decided. The optional two-resource scheme uses invented—but explicitly stated—differences in signal and interference power.

These simplifications are appropriate for illustrating metrics and for a low-cost exercise. Conclusions must **not** be presented as real V2X deployment predictions.

## Requirements

- Personal computer running Windows or Linux (no GPU, Matlab, Jupyter, or commercial license required).
- Python 3.10 or later (recommended).
- `numpy` and `matplotlib` from `requirements.txt`.
- Internet needed only to install Python and dependencies; all calculations run offline.

## Installation and execution

Open a terminal in this extracted folder. For Windows:

```powershell
py -m pip install -r requirements.txt
py exercise_01_ber.py
py exercise_02_interference.py
```

For Linux:

```bash
python3 -m pip install -r requirements.txt
python3 exercise_01_ber.py
python3 exercise_02_interference.py
```

If using a virtual environment, activate it before installing dependencies. Programs run without opening Jupyter. They save reproducible PNG figures and CSV results to the `results/` folder. If the command `python` is not recognized, use `py` on Windows or `python3` on Linux. Standard Python installations often use `python -m pip` or `py -m pip` rather than a bare `pip` command.

Run a faster test (less Monte Carlo precision):

```bash
python3 exercise_01_ber.py --bits 100000
python3 exercise_02_interference.py --packets 2000
```

Full default runs were executed with these random seeds:

- Exercise 1: `--bits 500000 --seed 20261026`.
- Exercise 2: `--packets 8000 --packet-bits 128 --seed 20261027`.

Any change to seeds or sample sizes can slightly change Monte Carlo estimates. A 0% simulated BER or 100% simulated PDR means no observed errors in a *finite sample*, not mathematical perfection.

## Outputs

- `results/exercise_01_ber.png` and `.csv`: BER curves for uncoded BPSK in AWGN and Rayleigh fading; theory and Monte Carlo.
- `results/exercise_02_sinr.png`: effective SINR for two options versus the option-A interference-to-noise ratio.
- `results/exercise_02_pdr.png` and `exercise_02_interference.csv`: simulated PDR for 128-bit packets, with and without simplified resource selection.

## Learning objectives and exercise structure

Exercise 1: Identify how BER changes with Eb/N0, validate a Monte Carlo implementation against ideal analytical benchmarks, and explain why a Rayleigh channel with fading behaves differently from AWGN.

Exercise 2: Identify SINR and PDR effects of interference, compare two hypothetical resource options, and explain when a higher-SINR selection improves packet success and why it cannot guarantee delivery.

Please read `STUDENT_GUIDE.md` and `SOLUTIONS.md`. `ASSESSMENT_RUBRIC.md` offers a lightweight assessment scheme. The presentation uses prerecorded graphs; Python need not be executed during the two-hour lecture.

## Reproduction protocol

1. Record Python/NumPy/Matplotlib versions with `python -m pip show numpy matplotlib`.
2. Run both commands with original default arguments.
3. Verify the CSV files and compare generated plots with the `results` directory.
4. Perform the tasks in the student guide, record observations and include both plots in any short report.
5. State the assumptions, seed and sample size in your report.

**Created for an educational workshop.** Prepared simulations demonstrate simplified signal and packet models; no claim is made that students have already performed the practical session.
