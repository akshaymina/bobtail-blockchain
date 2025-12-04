
def variance_ratio_theory(k: int) -> float:
    if k < 1:
        raise ValueError("k must be >= 1")
    return (8*k + 4) / (6*(k*k + k))
