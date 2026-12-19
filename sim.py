"""Problem #2: The Latency Race — simulator.

Two market makers quote the same spread s around fair value. The rival is
faster: they match any tighter quote immediately and take all the flow if
you quote wider, so s is pinned. Uninformed flow is split equally; each
maker earns revenue R per clock from it.

News jumps fair value by J > s with probability mu per clock (direction
random). Your quote is then stale -- on one side it is J - s through fair
value -- for L clocks until your cancel/update lands. In each exposed
clock a sniper arrives with probability q, independently, and picks off
the stale quote once, costing you J - s.

This file is the simulator only. The closed form is the problem: derive
expected PnL per clock as a function of R, mu, J, s, q, and L, find the
breakeven latency, and decide whether buying speed pays. Solution in
seven days at twoclockslate.substack.com.

Stylization: jumps are independent across clocks and pickoff losses are
additive; the simulator implements exactly that process.
"""
import random


def simulate(R, mu, J, s, q, L, clocks=400_000, seed=1):
    """Monte Carlo estimate of expected PnL per clock."""
    rng = random.Random(seed)
    total = 0.0
    for _ in range(clocks):
        total += R
        if rng.random() < mu:  # news jump; quote stale for L clocks
            for _ in range(L):
                if rng.random() < q:  # sniper picks off the stale quote
                    total -= J - s
                    break
    return total / clocks


if __name__ == "__main__":
    # Numeric instance from the problem statement:
    # s=2, J=12, mu=q=0.3, uninformed flow 2/clock split evenly -> R=2.
    R, mu, J, s, q = 2.0, 0.3, 12, 2, 0.3
    for L in (1, 2, 3, 4, 8):
        print(f"L={L}: simulated PnL/clock = {simulate(R, mu, J, s, q, L):.3f}")
