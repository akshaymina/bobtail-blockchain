
import numpy as np
from .theory import variance_ratio_theory

def gamma_params(k: int, rate_lambda: float):
    """Return (alpha, theta) for Gamma approximating Bobtail inter-arrival times.
    mean = 1/lambda; var = r_k / lambda^2; for Gamma(alpha,theta): mean=alpha*theta, var=alpha*theta^2
    => alpha=1/r_k, theta=r_k/lambda
    """
    r_k = variance_ratio_theory(k)
    alpha = 1.0 / r_k
    theta = r_k / rate_lambda
    return alpha, theta

def sample_interarrival(k: int, rate_lambda: float, rng: np.random.Generator) -> float:
    a, th = gamma_params(k, rate_lambda)
    return float(rng.gamma(shape=a, scale=th))

def sum_of_z(k: int, rate_lambda: float, z: int, rng: np.random.Generator) -> float:
    a, th = gamma_params(k, rate_lambda)
    return float(rng.gamma(shape=a*max(z,1), scale=th)) if z>0 else 0.0
