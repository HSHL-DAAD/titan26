"""TITAN'26 Exercise 2: simple V2X-inspired BPSK packet-link reliability.

Two hypothetical radio resource options: A has stronger desired signal but
higher interference; B loses 4 dB desired power and attenuates interference
by 12 dB. Gaussian noise and independent Gaussian interference are summed;
uncoded BPSK packets count as received only when ALL bits are correct.
The link selector chooses the higher expected SINR, not real NR-V2X behavior.
No deliberate jamming waveform and no actual radio transmissions.
"""
import argparse
import csv
from math import erfc, sqrt
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def run_link(rng, pkt_count, pkt_bits, desired_amp, noise_std, interference_std):
    bits = rng.integers(0,2,size=(pkt_count,pkt_bits),dtype=np.int8)
    x=2*bits.astype(float)-1
    y=desired_amp*x + rng.normal(0,noise_std,size=x.shape) + rng.normal(0,interference_std,size=x.shape)
    wrong=(y>=0) != (bits==1)
    return float(1-np.mean(np.any(wrong,axis=1))),float(np.mean(wrong))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packets',type=int,default=8000,help='Packets per option per I/N point')
    parser.add_argument('--packet-bits',type=int,default=128)
    parser.add_argument('--seed',type=int,default=20261027)
    parser.add_argument('--output',default='results')
    a=parser.parse_args()
    if a.packets<100 or a.packet_bits<8: parser.error('Require >=100 packets and >=8 bits per packet')
    out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
    rng=np.random.default_rng(a.seed)
    baseline_db=12.0; alt_desired_loss_db=4.0; alt_interference_reduction_db=12.0
    gamma0=10**(baseline_db/10)
    sigma_noise=sqrt(1/(2*gamma0))
    amp_A=1.0; amp_B=10**(-alt_desired_loss_db/20)
    inr_db=np.array([-15,-12,-9,-6,-3,0,3,6,9,12,15,18],float)
    rows=[]
    for db in inr_db:
        inr=10**(db/10)
        sigma_iA=sigma_noise*sqrt(inr)
        sigma_iB=sigma_iA*10**(-alt_interference_reduction_db/20)
        gamma_A=amp_A**2/(2*(sigma_noise**2+sigma_iA**2))
        gamma_B=amp_B**2/(2*(sigma_noise**2+sigma_iB**2))
        pdrA,berA=run_link(rng,a.packets,a.packet_bits,amp_A,sigma_noise,sigma_iA)
        pdrB,berB=run_link(rng,a.packets,a.packet_bits,amp_B,sigma_noise,sigma_iB)
        # The selection rule uses theoretical SINR; expected number of packets
        # is that of the selected option, under stationary independent trials.
        chosen='A' if gamma_A>=gamma_B else 'B'
        pdrS=pdrA if chosen=='A' else pdrB
        ber_theory_A=.5*erfc(sqrt(gamma_A));ber_theory_B=.5*erfc(sqrt(gamma_B))
        pdr_theoryA=(1-ber_theory_A)**a.packet_bits
        pdr_theoryB=(1-ber_theory_B)**a.packet_bits
        rows.append([db,10*np.log10(gamma_A),10*np.log10(gamma_B),pdrA,pdrB,pdrS,chosen,berA,berB,pdr_theoryA,pdr_theoryB])
    cols=['INR_dB','SINR_A_dB','SINR_B_dB','PDR_A_MonteCarlo','PDR_B_MonteCarlo','PDR_Selected_MonteCarlo','Selected_Option','BER_A_MonteCarlo','BER_B_MonteCarlo','PDR_A_Theory','PDR_B_Theory']
    with (out/'exercise_02_interference.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(cols);w.writerows(rows)
    d=np.array([[float(r[j]) for j in [0,1,2,3,4,5,9,10]] for r in rows])
    plt.figure(figsize=(10,6.1),dpi=160)
    plt.plot(d[:,0],d[:,1],'-o',lw=2.7,color='#1B81A8',label='Option A: stronger signal')
    plt.plot(d[:,0],d[:,2],'-s',lw=2.7,color='#2BA78A',label='Option B: lower interference')
    plt.xlabel('Interference-to-noise ratio on option A (dB)',fontsize=12)
    plt.ylabel('Effective SINR (dB)',fontsize=12)
    plt.title('Exercise 2 | Effective SINR versus interference',fontsize=15)
    plt.grid(alpha=.3);plt.legend(fontsize=11);plt.tight_layout()
    plt.savefig(out/'exercise_02_sinr.png',bbox_inches='tight');plt.close()
    plt.figure(figsize=(10,6.1),dpi=160)
    plt.plot(d[:,0],100*d[:,3],'-o',lw=2.4,color='#1B81A8',label='Option A — simulated PDR')
    plt.plot(d[:,0],100*d[:,4],'-s',lw=2.4,color='#D45F63',label='Option B — simulated PDR')
    plt.plot(d[:,0],100*d[:,5],'-^',lw=3.0,color='#239D8A',label='Choose higher-SINR option')
    plt.xlabel('Interference-to-noise ratio on option A (dB)',fontsize=12)
    plt.ylabel('Packet delivery ratio (%)',fontsize=12)
    plt.title('Exercise 2 | Uncoded 128-bit packets under Gaussian interference',fontsize=14)
    plt.ylim(-3,103);plt.grid(alpha=.3);plt.legend(fontsize=10)
    plt.figtext(.5,.012,f'{a.packets:,} packets / option / point • seed {a.seed} • no channel coding / collisions / protocol stack',ha='center',fontsize=8.7,color='#555555')
    plt.tight_layout(rect=(0,.035,1,1));plt.savefig(out/'exercise_02_pdr.png',bbox_inches='tight');plt.close()
    print('EXERCISE 2: independent Gaussian noise and interference, uncoded packet reception')
    for row in rows:
        print('INR %+3.0f dB | SINR A=%+5.1f B=%+5.1f dB | PDR A=%5.1f%% B=%5.1f%% selected=%s:%5.1f%%'%(row[0],row[1],row[2],row[3]*100,row[4]*100,row[6],row[5]*100))
    print('Saved in:',out.resolve())

if __name__=='__main__': main()
