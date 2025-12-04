
# Plot B: Empirical variance ratio vs k with theory overlay
import os, numpy as np, matplotlib.pyplot as plt
from bobtail.constants import DEFAULT
from bobtail.theory import variance_ratio_theory
from bobtail.samplers import sample_interarrival
from bobtail.utils import log

def main():
    outdir = os.path.join(os.path.dirname(__file__), "..", "outputs")
    os.makedirs(outdir, exist_ok=True)

    params = DEFAULT
    rng = np.random.default_rng(params.seed)

    ks = [1,5,10,20,40, 80, 100, 200, 400, 600, 800, 1000]
    n_blocks = 6000
    rate = 1.0/params.T

    # baseline at k=1
    base = [sample_interarrival(1, rate, rng) for _ in range(n_blocks)]
    var1 = np.var(base)

    emp_x, emp_y = [], []
    th_x, th_y = [], []

    for k in ks:
        if k == 1:
            vk = var1
        else:
            xs = [sample_interarrival(k, rate, rng) for _ in range(n_blocks)]
            vk = np.var(xs)
        emp_x.append(k); emp_y.append(vk/var1)
        th_x.append(k); th_y.append(variance_ratio_theory(k))

    import matplotlib.pyplot as plt
    plt.figure(figsize=(7,5))
    plt.plot(emp_x, emp_y, marker='o', label='Empirical (MC)')
    plt.plot(th_x, th_y, marker='x', linestyle='--', label='Theory (Theorem 2)')
    plt.xlabel('k')
    plt.ylabel('Variance ratio  Var(Y_k)/Var(Y_1)')
    plt.title('Bobtail variance reduction vs k')
    plt.legend()
    path = os.path.join(outdir, 'plot_B_variance_ratio.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    log(f"Saved {path}")

if __name__ == '__main__':
    main()
