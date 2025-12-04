
# Plot C: Double-spend success heatmaps (qualitative Fig. 6)
import os, numpy as np, matplotlib.pyplot as plt
from bobtail.constants import DEFAULT
from bobtail.samplers import sample_interarrival
from bobtail.utils import log

def ds_success_prob(k: int, q: float, z: int, trials: int, rng: np.random.Generator, T: float) -> float:
    lam_total = 1.0/T
    lam_h = lam_total*(1.0-q)
    lam_a = lam_total*q
    if lam_a <= 0:
        return 0.0
    succ = 0
    for _ in range(trials):
        # Time until honest gets z confirmations
        t_h = sum(sample_interarrival(k, lam_h, rng) for _ in range(z)) if z>0 else 0.0
        # Count attacker blocks within t_h
        t = 0.0; a_blocks = 0
        while t <= t_h:
            t += sample_interarrival(k, lam_a, rng)
            if t <= t_h: a_blocks += 1
        if a_blocks >= z:
            succ += 1
    return succ/trials

def main():
    outdir = os.path.join(os.path.dirname(__file__), "..", "outputs")
    os.makedirs(outdir, exist_ok=True)

    params = DEFAULT
    rng = np.random.default_rng(params.seed)

    ks = [1,10,20,40]
    qs = np.round(np.linspace(0.1, 0.45, 8), 2)
    zs = list(range(0, 11))
    trials = 3000  # adjust for smoother heatmaps
    log("Starting double-spend success simulations …")

    for k in ks:
        heat = np.zeros((len(qs), len(zs)), dtype=float)
        for i, q in enumerate(qs):
            for j, z in enumerate(zs):
                p = ds_success_prob(k, float(q), int(z), trials, rng, params.T)
                heat[i, j] = p
        fig, ax = plt.subplots(figsize=(8,4.6))
        im = ax.imshow(heat, origin="lower", aspect="auto",
                       extent=[min(zs), max(zs), float(min(qs)), float(max(qs))])
        ax.set_xlabel("Confirmations z")
        ax.set_ylabel("Attacker share q")
        ax.set_title(f"Double-spend success (k={k})")
        cbar = plt.colorbar(im, ax=ax); cbar.set_label("Success prob.")
        path = os.path.join(outdir, f"plot_C_double_spend_k{k}.png")
        plt.savefig(path, dpi=150, bbox_inches='tight')
        log(f"Saved {path}")

if __name__ == '__main__':
    main()
