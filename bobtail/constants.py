
from dataclasses import dataclass

@dataclass(frozen=True)
class SimParams:
    # Target mean block time (seconds)
    T: float = 600.0
    # Network propagation delay (seconds) for orphan estimation baseline
    tau: float = 10.0
    # Random seed
    seed: int = 2025

DEFAULT = SimParams()
