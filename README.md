# 2D Ising Model Simulation

A 2D Ising model simulation visualizing electron spin dynamics using the Metropolis algorithm, dependent on system energy and temperature.

## How It Works
Each site on a 2D lattice represents an atom with an individual electron spin (up or down). At each step, a spin flip is proposed and the energy change (deltaE) is calculated:
- If Delta E < 0, the flip is accepted automatically.
- If Delta E > 0, the flip is accepted with probability P = e^{-\Delta E / Tkb).
- Variables used:
- L = 32
- T = 2J = 1
- MCS = 1000

## How to Run
```bash
pip install -r requirements.txt
python Spins.py
