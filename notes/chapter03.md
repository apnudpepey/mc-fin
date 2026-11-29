# Chapter 3: Generating sample paths

**Question this chapter answers:** How do we simulate whole paths of prices (not just
the end value), and what goes wrong when we only look at certain dates?

## 3.1 Brownian motion
- Rules: W(0) = 0; independent increments; $W(t+\Delta t) - W(t) \sim N(0, \Delta t)$.
- Typical move = $\sqrt{\Delta t}$ (std dev = sqrt of variance). Time always in YEARS.
  4 years → ±2; 9 years → ±3; 1 month → ±0.29; 1 day → ±0.063.
- Distance grows like sqrt(time) — same √ as MC error and vol scaling (20%/yr ≈ 1.26%/day).
- Random walk construction: $W(t_{i+1}) = W(t_i) + \sqrt{\Delta t}\,Z_{i+1}$ (= my cumsum in gbm_paths).

## Brownian bridge
- Build the SAME kind of path in a different order: end first, then midpoint, then quarters...
- Fill a point halfway between known a and b: $\frac{a+b}{2} + \sqrt{\text{gap}/4}\,Z$.
- Wiggle is smaller than a free step because it's pinned at both ends.
- Example: W(1) = 0.8, Z = -0.6 → W(0.5) = 0.4 - 0.3 = 0.1.
- Why: first normal decides the endpoint (random walk: every normal affects the end).
  Useful for stratification (Ch 4) and QMC (Ch 5). Not faster, not more accurate on its own.
- Check: variance of W at t = j/8 came out ≈ t.

## 3.2.2 Barrier options (down-and-out call)
- Normal call, but worth 0 if the price ever touches B. Cheaper: pays same or 0 on every path.
- Checking only on dates misses dips between checks → dead paths counted alive → biased HIGH.
  (Lookback was biased LOW: missed peaks.)
- My numbers (B = 90, continuous price 8.665): m=4 → 9.96 (+1.30), m=12 → 9.55,
  m=52 → 9.17, m=252 → 8.94 (+0.27). SE stayed 0.033 — can't see bias.
- Bias ∝ 1/√m: hidden wiggle between checks ≈ σ√Δt.
- Fixes: simulate the contract's actual monitoring dates (then no bias), or shift the barrier:
  $B e^{0.5826\sigma\sqrt{\Delta t}}$ → monthly checks gave 8.64 (closer than daily without it).

## 3.2.3 Several assets (basket call)
- Correlated luck: $X_2 = \rho Z_1 + \sqrt{1-\rho^2}\,Z_2$, each stock gets its own GBM.
- My numbers (50/50 basket): ρ = -0.5 → 6.88, 0 → 8.32, 0.5 → 9.48, 0.9 → 10.28, 1 → 10.46.
- Higher ρ → stocks don't cancel → basket swings more → option worth more.
- Check: ρ = 1 → basket = one stock → must equal BS 10.45 (test caught a missing discount).

## 3.5 Jumps (Merton)
- Jumps arrive at rate λ (exponential waiting times, Poisson count); each multiplies by e^J.
- Compensation: drift $r - \frac12\sigma^2 - \lambda\kappa$, κ = average % jump,
  so the average price stays $S_0 e^{rT}$ (no-crash paths end higher, crash paths lower).
- My numbers: λ = 0.5, μJ = -0.1, σJ = 0.15 → call ≈ 11.66 (Merton formula 11.66) vs BS 10.45.
- Jumps add spread → call worth more, even though jumps are mostly down.
  Explains the volatility smile (OTM puts expensive).

## Big pattern across chapters
An option's value comes from spread: Asian (less spread) cheaper, basket with high ρ and
jumps (more spread) dearer. Discrete checks cause bias the SE can't see.

## Random horizon: does anything change?
Horizon is like a jump time (exponential); a path can be "killed" at a random time, like
a barrier that's hit at a random moment.

## Questions
1. "How does a Brownian motion scale with time?" → sqrt(t); daily vol = annual / sqrt(252).
2. "Your barrier option simulation uses daily steps. Is it right?" → biased high if the barrier
   is continuous; check contract, or use the barrier shift.
3. "How does correlation affect a basket option?" → higher ρ, more spread, more value.
4. "Why add jumps to Black-Scholes?" → real gaps/crashes, fat tails, volatility smile.