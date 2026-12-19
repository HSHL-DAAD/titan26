"""TITAN'26 Exercise 1: reproducible uncoded BPSK Monte Carlo BER curves.

Models: coherent BPSK in real AWGN, and coherent BPSK in flat Rayleigh fading
with perfect channel-state information. No V2X standard is modeled.
"""
import argparse
import csv
from pathlib import Path
from math import erfc, sqrt

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bits', type=int, default=500_000, help='Bits per Eb/N0 sample (default 500000)')
    parser.add_argument('--seed', type=int, default=20261026)
    parser.add_argument('--output', default='results')
    args = parser.parse_args()
    if args.bits < 1000:
        parser.error('--bits must be at least 1000')
    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(args.seed)
    eb_db = np.arange(-2, 9, 2, dtype=float)
    rows = []
    for db in eb_db:
        gamma = 10**(db/10)
        bits = rng.integers(0, 2, size=args.bits, dtype=np.int8)
        x = 2*bits.astype(float)-1
        sigma = np.sqrt(1.0/(2*gamma))
        # Real AWGN, coherent BPSK
        y_awgn = x + rng.standard_normal(args.bits)*sigma
        ber_awgn = np.count_nonzero((y_awgn >= 0) != (bits == 1))/args.bits
        theory_awgn = 0.5*erfc(sqrt(gamma))
        # Flat unit-mean-power complex Rayleigh channel, with perfect CSI;
        # complex AWGN has E[|n|^2] = 1/gamma.
        h = (rng.standard_normal(args.bits)+1j*rng.standard_normal(args.bits))/sqrt(2)
        n = sigma*(rng.standard_normal(args.bits)+1j*rng.standard_normal(args.bits))
        y_rayleigh = h*x+n
        # Maximum-ratio coherent decision; no channel estimation errors.
        received = (np.real(np.conj(h)*y_rayleigh) >= 0)
        ber_rayleigh = np.count_nonzero(received != (bits == 1))/args.bits
        theory_rayleigh = 0.5*(1.0-sqrt(gamma/(1+gamma)))
        rows.append([db, args.bits, ber_awgn, theory_awgn, ber_rayleigh, theory_rayleigh])
    with (out/'exercise_01_ber.csv').open('w', newline='', encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['EbN0_dB','n_bits','BER_AWGN_MonteCarlo','BER_AWGN_Theory','BER_Rayleigh_MonteCarlo','BER_Rayleigh_Theory']); w.writerows(rows)
    data=np.array(rows,float)
    plt.figure(figsize=(10,6.2), dpi=160)
    plt.semilogy(data[:,0],data[:,3],'-',color='#1B81A8',lw=2.5,label='AWGN — theory')
    plt.semilogy(data[:,0],np.where(data[:,2]>0,data[:,2],np.nan),'o',color='#1B81A8',markersize=8,label='AWGN — Monte Carlo')
    plt.semilogy(data[:,0],data[:,5],'-',color='#D45F63',lw=2.5,label='Rayleigh — theory')
    plt.semilogy(data[:,0],np.where(data[:,4]>0,data[:,4],np.nan),'s',color='#D45F63',markersize=6.7,label='Rayleigh — Monte Carlo')
    plt.ylim(1e-5,.3);plt.xlim(-2.5,8.5); plt.xlabel(r'$E_b/N_0$ (dB)',fontsize=13)
    plt.ylabel('Bit error rate (BER)',fontsize=13)
    plt.title('Exercise 1 | Coherent BPSK: model versus Monte Carlo',fontsize=15)
    plt.grid(True,which='both',alpha=.23)
    plt.legend(loc='lower left',fontsize=11)
    plt.figtext(.5,.015,f'{args.bits:,} bits per point • seed {args.seed} • Rayleigh assumes perfect CSI',ha='center',fontsize=9,color='#555555')
    plt.tight_layout(rect=(0,.035,1,1))
    plt.savefig(out/'exercise_01_ber.png',bbox_inches='tight');plt.close()
    print('EXERCISE 1: coherent BPSK, Monte Carlo vs analytical benchmarks')
    for row in rows: print('Eb/N0 = %+3.0f dB | AWGN %.7g (th %.7g) | Rayleigh %.7g (th %.7g)'%(row[0],row[2],row[3],row[4],row[5]))
    print('Saved in:',out.resolve())

if __name__=='__main__':main()
