# 1.1.1 Principles of Monte Carlo

**Question this section answers:** How can random sampling compute an expectation (integral)? How accurate?
## Method:
Write the quantity as average $\mathbb{E}[f(U)]$, and estimate by averaging f over n random samples. Sample's SD gives a SE, and mean $\pm$ 1.96 SE is 95% confidence interval.
## Key formula(s)
Monte Carlo estimate:
$$
\hat\alpha_n = \frac{1}{n}\sum_{i=1}^{n} f(U_i)
$$

Sample standard deviation:
$$
s = \sqrt{\frac{1}{n-1}\sum_{i=1}^{n}\big(f(U_i) - \hat\alpha_n\big)^2}
$$

Standard error and 95% confidence interval:
$$
\text{SE} = \frac{s}{\sqrt{n}}, \qquad \hat\alpha_n \pm 1.96\,\text{SE}
$$
## Limitations:
- Halving the error needs 4 times the sample size
- In 1 dimension, grid method is faster. Monte Carlo only wins from dimensions > 4
- Assume independent samples
## My numbers
| Problem | n | Estimate | SE | True value | Within 2 SE? |
| --- | --- | --- | --- | --- | --- |
| π (darts) | 10,000 | 3.1488 | 0.0164 | 3.14159 | Yes |
| $\int_0^1 e^x\,dx$ | 10,000 | 1.7223 | 0.0049 | 1.71828 | Yes |

Same $n$, but $e^x$ is ~3× more accurate: it varies less, so $s$ is smaller.

# 1.1.2 First examples

**Question:** How do you price an option by simulation, and check the answer?

## Method
Simulate the stock with exact GBM, compute discounted payoffs, then average with an SE.
$S_T = S_0 \exp\big((r-\tfrac12\sigma^2)T + \sigma\sqrt T Z\big)$, payoff $e^{-rT}(S_T-K)^+$.
Path-dependent options (Asian) need prices at every date: take steps with a fresh $Z$ each.

## Example (my numbers)
- European call: MC 10.383 ± 0.047, BS 10.451 → inside 95% CI.
- Asian call (12 monthly): 6.198 ± 0.027. Cheaper because averaging reduces spread,
  and an option's value comes from spread (big upside kept, downside capped at 0).
- Check without a formula: Asian with m = 1 must equal BS (test passes).

## Key idea: layers
uniforms → normals → paths → payoffs → estimate ± SE. Randomness only at the bottom.

# 1.1.3 Efficiency

**Question:** How do you fairly compare two estimators, and what if one is biased?

## Idea 1: compare σ² × τ, not σ² alone
SE with budget s is $\sqrt{\sigma^2\tau/s}$.
Example (mine): one jump vs 252 exact steps for the same European call.
Same variance (219 vs 220), but steps are ~550× slower → ~550× worse σ²τ.
In 1 second: jump SE ≈ 0.003, walk SE ≈ 0.072.

## Idea 2: bias doesn't go away with more paths
Example (mine): lookback checked quarterly misses peaks between checks.
m = 4: bias −5.46 = 182 SEs. The SE said ±0.06 — it can't see bias.
Three sources: approximate steps (model), occasional checks (payoff),
noisy estimate inside a max (nested / compound / American → biased high, Jensen).

## Idea 3: MSE = bias² + variance, and the budget trade-off
More checks → less bias but fewer paths → more variance.
My lookback: bias ∝ 1/√m (β = 1/2) → best error ∝ s^(-1/4), slower than s^(-1/2).
Rule (β = η = 1): budget × 8 → halve the step size.

## Interview question
"Your pricer's 95% CI is very narrow. Can you trust the price?"
My answer: the CI only covers random noise. It says nothing about bias from discretisation,
model error or nested estimates. Check against a known case (BS, m = 1) or refine the time
steps and see if the price moves.