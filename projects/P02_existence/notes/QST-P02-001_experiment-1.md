# QST-P02-001, experiment 1: numerical estimate of E_2(R)

Date: 2026-12-16. Script: `projects/P02_existence/experiments/qst_p02_001_estimate_E2.py`
(seed 20261216; SLSQP minimax on a 401-point grid, 21 starts per R, re-evaluated on
20001 points). Evidence level of the outcome: E2 (experiment). Nothing here is a proof.

## Result

| R | E_2(R) upper estimate | R^2 E_2(R) | R^2 x error of central difference |
|---|---|---|---|
| 4 | 1.594e-07 | 2.551e-06 | 0.0121 |
| 8 | 3.571e-08 | 2.286e-06 | 0.0110 |
| 16 | 8.703e-09 | 2.228e-06 | 0.0107 |
| 32 | 2.162e-09 | 2.214e-06 | 0.0106 |
| 64 | 5.397e-10 | 2.211e-06 | 0.0106 |

Empirical decay slope between consecutive R: 2.20, 2.10, 2.05, 2.02, 2.01, 2.006, 2.003, 2.001.

1. The order R^-2 of the proposition in the plan is reproduced, but the constant 1/96
   of the plain central difference is far from optimal: the optimizer is about 4800
   times better.
2. Every optimum has the symmetric central-difference shape
   c1 = -c2 ~ n/2, b1 = -b2 ~ 1/n, w1 = w2 = w, plus corrections of order 1/n^2 in
   w, c0 and the scale.

## Explanation (sketch, to be written as a proof)

With h = 1/n, w = 1 + alpha/n^2, scale (1 + delta/n^2) and c0 = beta/n^2, Taylor
expansion gives

    Phi(theta_n)(x) - sigma'(x) = n^-2 [ sigma'''(x)/6 + alpha x sigma''(x) + delta sigma'(x) + beta ] + O(n^-4),

uniformly on [-1,1], and ||theta_n||^2 = n^2/2 + O(1). Hence

    E_2(R) <= (C* + o(1)) R^-2,
    C* = (1/2) min_{alpha, delta, beta} || sigma'''/6 + alpha x sigma'' + delta sigma' + beta ||_{inf, [-1,1]}.

A linear program on 20001 points gives
min = 4.3302e-06, so **C* ~ 2.1651e-06**, with alpha ~ 0.17487, delta ~ -0.017808,
beta ~ 0.025281, and 7 alternation points.

Consistency with the optimizer: c0 n^2 = 0.02528 at R = 64 matches beta; R^2 E_2 ->
2.21e-06 is within about 2 % of C* (the optimizer is a local method; the residual gap
is not explained yet).

## Status and next steps

- Upper bound with constant C*: provable from the expansion above; write the proof
  with an explicit O(n^-4) remainder (derivation file `derivations/QST-P02-001.md`).
- Registered conjecture CON-001: R^2 E_2(R) -> C*. The numerics found no configuration
  beating the symmetric ansatz, but SLSQP is local; this is not evidence of optimality
  beyond E2.
- Open: lower bound (any c > 0), and whether asymmetric configurations can beat C*.
