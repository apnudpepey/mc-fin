# Chapter 4: Variance reduction

**Question:** How do we shrink σ (not just add paths)? Judge by σ² × τ.

## 4.1 Control variates
- Measure something alongside the payoff whose exact mean you know; nudge by its error.
  $\hat C_{CV} = \hat C - b(\bar X - \mathbb E[X])$, $b = \mathrm{Cov}(Y,X)/\mathrm{Var}(X)$ (best-fit slope).
- Variance ratio = $1/(1-\rho^2)$. ρ = 0 → no help; ρ = 0.99 → 50×.
- European with S_T control (mean 105.13): SE 0.047 → 0.018 (≈ 7×), b ≈ 0.64.
  Arithmetic Asian with geometric Asian control (exact 5.940, ρ = 0.9996): SE 0.027 → 0.0008 (≈ 1,300×).
- Direction: control came out high → target probably high → nudge down.

## 4.2 Antithetic variates
- Pair Z with −Z (equally likely); lucky + unlucky partly cancel.
- SE: average each pair first, pass the n pair averages. Compare with 2n plain paths (same work).
- Helps in proportion to how straight the payoff is in Z: S_T 25×, K=70 17×, K=100 2×, K=150 1×.

## 4.3 Stratified sampling (+ 4.4 Latin hypercube)
- Split [0,1) into K slots, one draw per slot: $U_i = (i + V_i)/K$, then $Z = \Phi^{-1}(U)$.
- Removes "too many lucky years" noise. SE: independent batches, pass batch averages.
- European: K = 10 → 12×, 100 → 150×, 1,000 → 2,600×.
- Many dimensions: K^d cells (4^12 ≈ 17 million). Fix: stratify only the endpoint
  (first normal of the Brownian bridge). Latin hypercube: spread each dimension separately.

## 4.6 Importance sampling
- Rare payoffs: shift Z to N(μ, 1) so the event is common, weight by $e^{-\mu Z + \mu^2/2}$.
- Weight = real likelihood / sampled likelihood: things you made common count less.
- Mine (K = 150, 3% pay): μ ≈ 1.88 (aim at strike) → 50% pay, SE 0.009 → 0.0013 (≈ 50×).
  Forgetting weights → 12.96 (36× too high). Too big a shift (μ = 5) → no better than plain.

## Which method when
(the comparison table)

## Questions
1. "You used antithetics. How did you compute the SE?" → average pairs first.
2. "Why is the geometric Asian a good control for the arithmetic Asian?"
3. "How would you price a deep OTM option efficiently?" → importance sampling.
4. "Can variance reduction make things worse?" → yes: bad IS shift; or σ² drops but τ rises.