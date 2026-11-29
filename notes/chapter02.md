# Chapter 2: Generating random numbers and random variables

**Question this chapter answers:** The computer only gives uniforms on [0,1).
How do we turn them into the distributions a model needs?

## 2.1 Where uniforms come from
- Pseudo-random: fake random, started from a seed, that's why it can be reproduced. Same seed → same numbers.
- LCG: $x_{i+1} = a x_i \bmod m$, $u_i = x_i / m \in [0,1)$. Seed can't be 0.
- Example: a=6, m=11, seed 1 → 6, 3, 7, 9, 10, 5, 8, 4, 2, 1 (period 10).
  a=3 → 1, 3, 9, 5, 4 (period 5: never hits 2, 6, 7, 8, 10).
- Period must be far longer than the numbers used. 2^31 − 1 ≈ 2.1 billion ≈ 8 runs of
  1M paths × 252 steps → too short. NumPy PCG64: 2^128, so that we don't get repeated sequences.
- Hidden pattern: consecutive pairs of an LCG lie on lines (a=3, m=257 → 3 lines).
  Each number looks uniform alone; the pattern only shows in pairs.
- Code rule: one generator, created once, with a seed, passed into functions.

## 2.2.1 Inverse transform
- Set the CDF equal to U and solve: $X = F^{-1}(U)$.
- Idea: give each outcome a piece of [0,1) whose length = its probability.
- Exponential (rate λ): $X = -\ln(1-U)/\lambda$. Mean 1/λ, median ln2/λ (mean > median).
- Example (mine): λ = 2, U = 0.5 → X = 0.35 yr ≈ 4 months (median deadline).
- Random horizon: each path gets its own deadline from one uniform.

## 2.2.2 Acceptance–rejection
- Throw darts at a box around the density; keep x if the dart is under the curve.
- Kept x's follow the curve: tall parts get accepted more often.
- Cost: acceptance rate = area under curve / box area. Triangle f(x)=2x → 50%.
- Use when F can't be inverted. (Triangle can: $X = \sqrt U$.)

## 2.3 Normals
- Φ has no simple inverse → either approximate Φ⁻¹ (norm.ppf) or Box–Muller.
- Box–Muller: two independent normals form a round cloud (density depends only on distance).
  Squared distance $R = -2\ln U_1$ (exponential, mean 2), angle $V = 2\pi U_2$.
  $Z_1 = \sqrt R \cos V$, $Z_2 = \sqrt R \sin V$. Two uniforms → two independent normals.
- Example (mine): U1 = 0.368, U2 = 0.125 → R = 2, V = 45° → Z1 = Z2 = 1.0.
- Correlated: $X_1 = Z_1$, $X_2 = \rho Z_1 + \sqrt{1-\rho^2}\,Z_2$. ρ=0 independent, ρ=1 identical.
  Many assets: Cholesky, $X = AZ$ with $AA^\top = \Sigma$.

## Random horizon: does anything change?
Yes: the horizon is sampled by inverse transform (exponential). Each path = stock path + deadline.

## Interview questions
1. "How does a computer generate random numbers?" → seed + deterministic recipe; period, patterns.
2. "How would you simulate an exponential from a uniform?" → $-\ln(1-U)/\lambda$, and why.
3. "Explain Box–Muller." → round cloud, distance from exponential, uniform angle.
4. "How do you make two correlated normals?" → mix: $\rho Z_1 + \sqrt{1-\rho^2} Z_2$.