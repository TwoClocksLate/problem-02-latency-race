# Problem #2: The Latency Race

![The Latency Race setup: news jumps fair value by 12, your ask at fair + 2 is stale, and you stay exposed for 4 clocks while your rival cancels in 1](figure-setup.png)

Two market makers quote the same spread s around fair value. Your rival is
faster than you: quote wider and the uninformed flow goes to them; quote
tighter and they match you before the flow arrives. So s is pinned, the
uninformed flow splits evenly, and you earn revenue R per clock from it.

News jumps fair value by J > s with probability μ per clock, direction
random. Your quote is now stale — on one side it sits J − s through the
new fair value — and it stays stale for L clocks, until your cancel
lands. In each of those L clocks, a sniper arrives with probability q,
independently, and picks off the stale quote, costing you J − s.

Three questions:

1. What is your expected PnL per clock as a function of R, μ, J, s, q,
   and L? At what latency L* do you break even — and when does no such
   latency exist?
2. Numbers: s = 2, J = 12, μ = q = 0.3, and uninformed flow of 2 per
   clock split evenly, so R = 2. Your rival cancels in L = 1. You take
   L = 4. Same spread, same flow — what does each of you make per clock?
   How many clocks late can you be before you're losing money?
3. A vendor will cut your latency from L = 4 down to as low as L = 1,
   at an amortized cost of 0.35 per clock saved, per clock. The first
   step, 4 → 3, is worth less than 0.35. Do you buy? If so, how far do
   you go?

## Simulator

`sim.py` implements exactly the process above — simulation only, no
closed form. Run it with:

```
python3 sim.py
```

Beat the closed form if you can. Solution in seven days, next problem
Monday.

## How to submit

Post your solution in the comments on the Substack post, or open an
issue on this repo with your derivation or code. Best approaches get
featured in the solution post in seven days.

Full problem post: https://twoclockslate.substack.com


## Solution

Full solution: https://twoclockslate.substack.com/p/solution-2-the-latency-race-the-fourth

![Solution figure: EV per clock vs cancel latency](figure-solution.png)

![EV by latency table](table-latency.png)

![Vendor step values table](table-vendor-steps.png)

![Vendor package nets table](table-vendor-package.png)

![Vendor upgrade figure](figure-solution-2.png)
