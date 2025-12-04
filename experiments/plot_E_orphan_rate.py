
# Plot E: Orphan rate vs k with baseline 1 - exp(-tau/T)
import os, numpy as np, matplotlib.pyplot as plt, math
from bobtail.constants import DEFAULT
from bobtail.samplers import sample_interarrival
from bobtail.utils import log

def orphan_rate(k: int, N: int, tau: float, rng):
    xs = [sample_interarrival(k, 1.0/DEFAULT.T, rng) for _ in range(N+1)]
    # orphan event if next block arrives within tau (approximation)
    count = sum(1 for i in range(N) if xs[i] <= tau)
    return count / N

def main():
    outdir = os.path.join(os.path.dirname(__file__), "..", "outputs")
    os.makedirs(outdir, exist_ok=True)
    params = DEFAULT
    rng = np.random.default_rng(params.seed)

    ks = [1,5,10,20,40]
    N = 12000
    tau = params.tau

    rates = []
    for k in ks:
        log(f"Simulating orphan rate for k={k} …")
        rates.append(orphan_rate(k, N, tau, rng))

    baseline = 1.0 - math.exp(-tau/params.T)
    plt.figure(figsize=(7,5))
    plt.plot(ks, rates, marker='o', label='Empirical orphan rate')
    plt.hlines(baseline, ks[0], ks[-1], linestyles='--', label=f"Baseline 1 - exp(-tau/T) = {baseline:.3f}")
    plt.xlabel('k')
    plt.ylabel('Orphan rate (approx.)')
    plt.title(f'Orphan rate vs k  (tau={tau}s, T={params.T}s)')
    plt.legend()
    path = os.path.join(outdir, 'plot_E_orphan_rate.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    log(f"Saved {path}")

if __name__ == '__main__':
    main()
