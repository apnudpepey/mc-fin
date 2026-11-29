# Results

All prices use S0 = 100, K = 100, r = 5%, σ = 20%, T = 1 unless stated.

| Method | Option | n | Price | SE | Benchmark | Variance ratio | Time (s) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Plain MC | European call | 100,000 | 10.383 | 0.047 | BS 10.451 (inside 95% CI) | 1 | |
| Plain MC | Asian call, 12 monthly dates | 100,000 | 6.198 | 0.027 | No closed form; m = 1 matches BS | 1 | |
| Plain MC | Lookback, m = 4 / 12 / 52 / 252 | 100,000 | 8.84 / 10.86 / 12.56 / 13.52 | 0.03 | Continuous 14.29; bias −5.46 → −0.77 (≈ 1/√m) | 1 | |
| Plain MC | Down-and-out call, B = 90, m = 4 / 12 / 52 / 252 | 200,000 | 9.96 / 9.55 / 9.17 / 8.94 | 0.033 | Continuous 8.665; bias +1.30 → +0.27 | 1 | |
| Plain MC | Basket call (2 stocks, 50/50), ρ = −0.5 / 0 / 0.5 / 0.9 / 1 | 400,000 | 6.88 / 8.32 / 9.48 / 10.28 / 10.46 | ≈ 0.02 | ρ = 1 matches BS 10.45 | 1 | |
| Plain MC | European call, Merton jumps (λ = 0.5, μJ = −0.1, σJ = 0.15) | 1,000,000 | ≈ 11.66 | 0.017 | Merton formula 11.66 (BS without jumps 10.45) | 1 | |
| Control variate (S_T) | European call | 100,000 | ≈ 10.45 | 0.018 | BS 10.451 | ≈ 6.9 | |
| Control variate (geometric Asian) | Asian call, 12 monthly | 100,000 | ≈ 6.156 | 0.0008 | geometric exact 5.940 used as control | ≈ 1,300 | |
| Antithetic | European call | 50,000 pairs (100,000 payoffs) | ≈ 10.47 | 0.033 | BS 10.451 | ≈ 2 | |
| Stratified (1,000 strata × 100 batches) | European call | 100,000 | ≈ 10.450 | 0.0009 | BS 10.451 | ≈ 2,600 | |
| Importance sampling (μ ≈ 1.88) | European call, K = 150 | 100,000 | ≈ 0.360 | 0.0013 | BS 0.3596 | ≈ 50 | |