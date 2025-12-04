
# Bobtail — Full Simulation Suite (Plots A–E)

This project generates all plots you asked for, with progress logs so you can see it working.

## Install & Run (Ubuntu)
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python run_all.py
```

## What you get (in `outputs/`)
- `plot_A_fig5_cdf.png` — CDF of inter-block time (k ∈ {1,10,20,40}).
- `plot_B_variance_ratio.png` — variance ratio vs k with the Theorem 2 curve overlay.
- `plot_C_double_spend_k{1,10,20,40}.png` — double-spend success heatmaps.
- `plot_D_selfish_gamma0.png` and `plot_D_selfish_gamma1.png` — selfish-mining payoff vs q.
- `plot_E_orphan_rate.png` — orphan rate vs k with baseline 1−exp(−tau/T).

## Modeling notes
- Inter-arrival times follow a **Gamma** distribution whose mean and variance match Bobtail’s target mean `T` and variance scaling `r_k = (8k+4)/(6(k^2+k))` (Theorem 2). This is a standard approximation that reproduces the paper’s qualitative trends while running fast.
- Double-spend: attacker with share `q` races a private fork; merchant waits `z` confirmations. We count success when attacker has mined `≥ z` blocks by the time honest reaches `z`.
- Selfish-mining: Eyal–Sirer strategy with lead management and tie-break parameter `gamma ∈ {0,1}`.
- Orphan rate: approximate an orphan if a subsequent block lands within propagation delay `τ` (default `10s`) — shows Bobtail at or below baseline `1−exp(−τ/T)`.

Tweak parameters in `bobtail/constants.py` (T, tau, seed). All scripts print timestamps and progress.
