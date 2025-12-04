
# Plot D: Selfish mining payoff vs q for gamma in {0,1}, for multiple k (qualitative Fig. 7)
import os, numpy as np, matplotlib.pyplot as plt
from bobtail.constants import DEFAULT
from bobtail.samplers import sample_interarrival
from bobtail.utils import log

def selfish_trial(k: int, q: float, gamma: float, rounds: int, rng: np.random.Generator, T: float):
    lam_total = 1.0/T
    lam_a = lam_total*q
    lam_h = lam_total*(1.0-q)
    # State per Eyal–Sirer (lead l): 0, 1, 2+
    lead = 0
    self_blocks = 0
    total_blocks = 0

    for _ in range(rounds):
        # race for next block
        t_a = sample_interarrival(k, lam_a, rng)
        t_h = sample_interarrival(k, lam_h, rng)
        if t_a < t_h:
            # attacker finds a block; keep it private
            lead += 1
        else:
            # honest finds a block
            if lead == 0:
                # honest extends public chain
                total_blocks += 1
            elif lead == 1:
                # publish private block to cause a tie
                # with prob gamma, attacker wins the tie
                total_blocks += 1
                if rng.random() < gamma:
                    self_blocks += 1
                # resolve: lead returns to 0
                lead = 0
            else:  # lead >= 2
                # publish one private block to stay ahead by (lead-1)
                self_blocks += 1
                total_blocks += 1
                lead -= 1

        # if attacker lead becomes 0 but has unpublished chain (shouldn't happen here), flush

    # flush any remaining lead: attacker publishes all; only the first extends main chain
    if lead > 0:
        # one of them will count on main chain
        self_blocks += 1
        total_blocks += 1

    return self_blocks, total_blocks

def payoff_curve(k: int, gamma: float, qs: np.ndarray, trials: int, rounds: int, rng: np.random.Generator, T: float):
    payoffs = []
    for q in qs:
        sb, tb = 0, 0
        for _ in range(trials):
            s, t = selfish_trial(k, float(q), gamma, rounds, rng, T)
            sb += s; tb += t
        payoffs.append(sb/max(1,tb))
    return np.array(payoffs)

def main():
    outdir = os.path.join(os.path.dirname(__file__), "..", "outputs")
    os.makedirs(outdir, exist_ok=True)

    params = DEFAULT
    rng = np.random.default_rng(params.seed)

    ks = [1,10,20,40]
    qs = np.round(np.linspace(0.1, 0.45, 15), 3)
    trials = 400
    rounds = 1200

    for gamma in [0.0, 1.0]:
        plt.figure(figsize=(7,5))
        for k in ks:
            log(f"Selfish mining sims: k={k}, gamma={gamma}")
            y = payoff_curve(k, gamma, qs, trials, rounds, rng, params.T)
            plt.plot(qs, y, label=f"k={k}")
        plt.plot(qs, qs, linestyle='--', label='Honest revenue = q')
        plt.xlabel('Attacker share q')
        plt.ylabel('Attacker revenue share')
        plt.title(f'Selfish mining revenue vs q  (gamma={gamma})')
        plt.legend()
        path = os.path.join(outdir, f"plot_D_selfish_gamma{int(gamma)}.png")
        plt.savefig(path, dpi=150, bbox_inches='tight')
        log(f"Saved {path}")

if __name__ == '__main__':
    main()
