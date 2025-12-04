
# Plot A: CDF of inter-block times for k = 1,10,20,40
import os, numpy as np, matplotlib.pyplot as plt
from bobtail.constants import DEFAULT
from bobtail.samplers import sample_interarrival
from bobtail.utils import log

def cdf(data):
    xs = np.sort(np.array(data, dtype=float))
    n = len(xs)
    ys = np.linspace(0,1,n,endpoint=False)
    ys = (np.arange(n))/(n-1) if n>1 else np.array([1.0])
    return xs, ys

def main():
    outdir = os.path.join(os.path.dirname(__file__), "..", "outputs")
    os.makedirs(outdir, exist_ok=True)

    params = DEFAULT
    rng = np.random.default_rng(params.seed)

    ks = [1,10,20,40]
    n_blocks = 4000
    rate = 1.0/params.T

    plt.figure(figsize=(7,5))
    for k in ks:
        log(f"Simulating CDF samples for k={k} …")
        samples = [sample_interarrival(k, rate, rng) for _ in range(n_blocks)]
        xs, ys = cdf(samples)
        plt.plot(xs, ys, label=f"k={k}")
    plt.xlabel("Inter-block time (s)")
    plt.ylabel("CDF")
    plt.title("Bobtail block-time CDF (k ∈ {1,10,20,40})")
    plt.legend()
    path = os.path.join(outdir, "plot_A_fig5_cdf.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    log(f"Saved {path}")

if __name__ == "__main__":
    main()
