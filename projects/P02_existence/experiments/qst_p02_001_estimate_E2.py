"""QST-P02-001, experiment 1: numerical estimate of E_2(R).

E_2(R) = inf_{||theta||_2 <= R} sup_{x in [-1,1]} |Phi(theta)(x) - sigma'(x)|,
Phi(theta)(x) = c0 + c1 sigma(w1 x + b1) + c2 sigma(w2 x + b2).

Method: minimax on a grid via SLSQP (epigraph form), multi-start from the central
difference construction, the forward construction and random points. The reported
value at each optimum is re-evaluated on a fine grid, so it is an upper estimate of
E_2(R) (up to grid resolution) for the parameters found. Numerical optimization cannot
certify a lower bound: a small R^2 E_2(R) that stays put only suggests a rate.

Usage: uv run --extra experiments python projects/P02_existence/experiments/qst_p02_001_estimate_E2.py
Output: results/qst_p02_001_E2.csv
"""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "results" / "qst_p02_001_E2.csv"
SEED = 20261216

X_OPT = np.linspace(-1.0, 1.0, 401)
X_EVAL = np.linspace(-1.0, 1.0, 20001)


def sig(t):
    return 0.5 * (1.0 + np.tanh(0.5 * t))


def target(x):
    s = sig(x)
    return s * (1.0 - s)


def net(theta, x):
    c0, c1, w1, b1, c2, w2, b2 = theta
    return c0 + c1 * sig(w1 * x + b1) + c2 * sig(w2 * x + b2)


def sup_err(theta, x=X_EVAL):
    return float(np.max(np.abs(net(theta, x) - target(x))))


def central_start(R):
    # theta_n = (0, n/2, 1, 1/n, -n/2, 1, -1/n), ||theta_n||^2 = n^2/2 + 2 + 2/n^2
    n2 = max(R**2 - 2.0, 1e-6) * 2.0  # solve approximately, then shrink to fit
    n = np.sqrt(n2)
    th = np.array([0.0, n / 2, 1.0, 1.0 / n, -n / 2, 1.0, -1.0 / n])
    while np.linalg.norm(th) > R:
        n *= 0.99
        th = np.array([0.0, n / 2, 1.0, 1.0 / n, -n / 2, 1.0, -1.0 / n])
    return th


def solve(R, start):
    tx = target(X_OPT)
    z0 = np.append(start, sup_err(start, X_OPT))
    cons = [
        {"type": "ineq", "fun": lambda z: z[7] - (net(z[:7], X_OPT) - tx)},
        {"type": "ineq", "fun": lambda z: z[7] + (net(z[:7], X_OPT) - tx)},
        {"type": "ineq", "fun": lambda z: R**2 - np.dot(z[:7], z[:7])},
    ]
    res = minimize(lambda z: z[7], z0, method="SLSQP", constraints=cons,
                   options={"maxiter": 2000, "ftol": 1e-15})
    th = res.x[:7]
    if np.linalg.norm(th) > R * (1 + 1e-9):
        th = th * R / np.linalg.norm(th)
    return th


def estimate(R, rng, n_random=20):
    starts = [central_start(R)]
    for _ in range(n_random):
        v = rng.normal(size=7)
        starts.append(v / np.linalg.norm(v) * R * rng.uniform(0.3, 1.0))
    best, best_th = np.inf, None
    for s in starts:
        th = solve(R, s)
        e = sup_err(th)
        if e < best:
            best, best_th = e, th
    return best, best_th, sup_err(central_start(R))


def main():
    rng = np.random.default_rng(SEED)
    OUT.parent.mkdir(exist_ok=True)
    rows = []
    for R in [4, 6, 8, 12, 16, 24, 32, 48, 64]:
        e, th, e_central = estimate(R, rng)
        rows.append({
            "R": R,
            "E2_upper_estimate": e,
            "R2_times_E2": R**2 * e,
            "central_construction_error": e_central,
            "R2_times_central": R**2 * e_central,
            "theta": " ".join(f"{t:.6g}" for t in th),
        })
        print(f"R={R:>3}  E2~{e:.3e}  R^2*E2={R**2 * e:.4f}  "
              f"central R^2*err={R**2 * e_central:.4f}")
    with OUT.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"written {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
