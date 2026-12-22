"""Computer-assisted certification of the constant C* of CON-001.

    m*  = min_{alpha, delta, beta} || sigma'''/6 + alpha x sigma'' + delta sigma' + beta ||_{inf, [-1,1]}
    C*  = m* / 2

Both bounds use ball (interval) arithmetic from Arb (python-flint). No LP solver output is
trusted: solver results only suggest which points and parameters to try.

Lower bound (de la Vallee Poussin / cofactor certificate). For points x_1..x_4 and the basis
phi = (1, sigma', x sigma''), let y_i = (-1)^i det(M without column i), M_ji = phi_j(x_i).
Then sum_i y_i phi_j(x_i) = 0 identically (Laplace expansion of a matrix with a repeated row),
so for every coefficient vector v and g = f + L v,
    |sum_i y_i f(x_i)| = |sum_i y_i g(x_i)| <= (sum_i |y_i|) max_i |g(x_i)| <= (sum_i |y_i|) ||g||.
Hence m* >= |sum y_i f(x_i)| / sum |y_i|. The y_i are enclosed in balls; the bound is the
lower endpoint of the resulting ball.

Upper bound. For fixed rational (alpha, delta, beta), sup |rho| over [-1,1] is enclosed by
bisection: on I = [m - r, m + r], rho(I) is contained in rho(m) + rho'(I) [-r, r] (mean value
theorem), with rho' evaluated in interval arithmetic on I. Subdivide until |rho(I)| <= U.

Usage: uv run --extra experiments python projects/P02_existence/derivations/certify_cstar.py
Writes projects/P02_existence/derivations/cstar_certificate.json
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx, fmpq

ctx.prec = 200
HERE = Path(__file__).resolve().parent
OUT = HERE / "cstar_certificate.json"

# Candidate parameters: the binary64 values returned by a rescaled LP on 200001 points,
# converted exactly to rationals. Any rationals give a valid upper bound.
PARAMS = {
    "alpha": Fraction(0.17486481124246464),
    "delta": Fraction(-0.01780822705279935),
    "beta": Fraction(0.025281059847219428),
}
TOL = Fraction(1, 10**12)


def q(fr: Fraction) -> arb:
    return arb(fmpq(fr.numerator, fr.denominator))


def derivs(x: arb):
    s = 1 / (1 + (-x).exp())
    d1 = s * (1 - s)
    d2 = d1 * (1 - 2 * s)
    d3 = d1 * (1 - 6 * d1)
    d4 = d2 * (1 - 12 * d1)
    return d1, d2, d3, d4


def rho(x: arb, a: arb, d: arb, b: arb) -> arb:
    d1, d2, d3, _ = derivs(x)
    return d3 / 6 + a * x * d2 + d * d1 + b


def drho(x: arb, a: arb, d: arb) -> arb:
    # rho' = sigma''''/6 + alpha (sigma'' + x sigma''') + delta sigma''
    d1, d2, d3, d4 = derivs(x)
    return d4 / 6 + a * (d2 + x * d3) + d * d2


# ---------------------------------------------------------------- upper bound

def certify_upper(params=PARAMS, tol=TOL, max_boxes=5_000_000, max_depth=60, *, return_bound=False):
    """Branch and bound: returns U with sup_[-1,1] |rho| <= U, certified.

    best_lo is a certified lower bound of |rho| at some evaluated point; a box is discarded
    once its enclosure is <= best_lo + tol. Since best_lo only grows, every discarded box
    satisfies the final bound best_lo + tol.
    """
    a, d, b = (q(params[k]) for k in ("alpha", "delta", "beta"))
    tol_a = q(tol)
    stack = [(Fraction(-1), Fraction(1), 0)]
    best_lo = arb(0)
    boxes = 0
    deepest = 0
    covered = Fraction(0)  # AUD-C07: total length of discarded (certified) boxes
    while stack:
        lo, hi, depth = stack.pop()
        boxes += 1
        if boxes > max_boxes or depth > max_depth:
            raise RuntimeError("upper certificate did not converge")
        deepest = max(deepest, depth)
        m = (lo + hi) / 2
        r = (hi - lo) / 2
        rm = rho(q(m), a, d, b)
        if abs(rm).lower() > best_lo.lower():
            best_lo = arb(abs(rm).lower())
        rad = arb(fmpq(r.numerator, r.denominator)).upper()
        xI = arb(fmpq(m.numerator, m.denominator), rad)
        enc = rm + drho(xI, a, d) * arb(0, rad)
        if abs(enc).upper() <= (best_lo + tol_a).lower():
            covered += hi - lo
            continue
        stack += [(lo, m, depth + 1), (m, hi, depth + 1)]
    if covered != 2:  # AUD-C07: certified boxes must tile [-1, 1] exactly
        raise RuntimeError(f"coverage {covered} != 2")
    U = (best_lo + tol_a).upper()
    report = {"covered_length": str(covered), "upper_bound_m": arb(U).str(15), "boxes": boxes, "max_depth": deepest,
              "best_point_value": best_lo.str(15), "tol": str(tol)}
    return (report, U) if return_bound else report


# ---------------------------------------------------------------- lower bound

def basis_and_target(x: arb):
    d1, d2, d3, _ = derivs(x)
    return [arb(1), d1, x * d2], d3 / 6


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def cofactor_bound(points: list[Fraction]) -> arb:
    # The cofactor inequality uses exactly four distinct evaluation points
    # in the domain of the uniform norm. Outside points cannot certify m*.
    if len(points) != 4 or len(set(points)) != 4 or any(not -1 <= p <= 1 for p in points):
        raise ValueError("expected four distinct rational points in [-1, 1]")
    cols, fvals = [], []
    for p in points:
        phi, f = basis_and_target(q(p))
        cols.append(phi)
        fvals.append(f)
    ys = []
    for i in range(4):
        sub = [c for k, c in enumerate(cols) if k != i]  # 3 columns, each a list of 3 basis values
        mat = [[sub[col][row] for col in range(3)] for row in range(3)]
        ys.append((-1) ** i * det3(mat))
    num = abs(sum(y * f for y, f in zip(ys, fvals)))
    den = sum(abs(y) for y in ys)
    if not den.lower() > 0:  # AUD-C03
        raise ValueError("cofactor weights not certified nonzero for these points")
    return num / den


def extremal_points(params=PARAMS, n=200001):
    a, d, b = (float(params[k]) for k in ("alpha", "delta", "beta"))
    import math

    def r(x):
        s = 1 / (1 + math.exp(-x))
        d1 = s * (1 - s)
        return d1 * (1 - 6 * d1) / 6 + a * x * d1 * (1 - 2 * s) + d * d1 + b

    xs = [-1 + 2 * i / (n - 1) for i in range(n)]
    vals = [abs(r(x)) for x in xs]
    pts = [xs[0], xs[-1]]
    vmax = max(vals)
    for i in range(1, n - 1):
        if vals[i] >= vals[i - 1] and vals[i] >= vals[i + 1] and vals[i] > 0.9 * vmax:
            pts.append(xs[i])
    return sorted(set(Fraction(x).limit_denominator(10**12) for x in pts))


def certify_lower(points=None, *, return_bound=False):
    points = extremal_points() if points is None else points
    best, best_set = arb(0), None
    for subset in itertools.combinations(points, 4):
        try:
            lb = cofactor_bound(list(subset))
        except ValueError:  # degenerate subset (e.g. symmetric pairs): weights vanish
            continue
        if lb.lower() > best.lower():
            best, best_set = lb, subset
    if best_set is None:
        raise RuntimeError("no positive certified cofactor bound")
    L = best.lower()
    report = {"points": [str(p) for p in best_set], "lower_bound_m": arb(L).str(15),
              "candidate_points": [str(p) for p in points]}
    return (report, L) if return_bound else report


def _exact_fraction(x: arb) -> Fraction:
    """Convert a finite, exact Arb endpoint to its exact dyadic rational."""
    mantissa, exponent = x.man_exp()
    return Fraction(int(mantissa)) * Fraction(2) ** int(exponent)


def _round_endpoint(x: arb, digits: int, *, upward: bool) -> str:
    """Round positive endpoint to 'digits' significant decimal digits outward.

    The last displayed zero preserves the existing .9e publication format.
    No binary64 conversion or dependence on Python assertions.
    """
    v = _exact_fraction(x.upper() if upward else x.lower())
    if v <= 0 or digits < 1:
        raise ValueError("positive endpoint and at least one significant digit required")
    exponent = len(str(v.numerator)) - len(str(v.denominator))
    if v < Fraction(10) ** exponent:
        exponent -= 1
    scale = Fraction(10) ** (exponent - digits + 1)
    units = -((-v) // scale) if upward else v // scale
    if units == 10 ** digits:
        units //= 10
        exponent += 1
    significand = str(units).zfill(digits)
    out = f"{significand[0]}.{significand[1:]}0e{exponent:+03d}"
    value = Fraction(out)
    if (upward and value < v) or (not upward and value > v):
        raise RuntimeError("decimal endpoint not rounded outward")
    return out


def _round_down(x: arb, digits: int) -> str:
    return _round_endpoint(x, digits, upward=False)


def _round_up(x: arb, digits: int) -> str:
    return _round_endpoint(x, digits, upward=True)


def _versions():
    import platform
    import flint
    return {"python": platform.python_version(), "python-flint": flint.__version__}


def main():
    # Keep the original Arb endpoints; .str(...) is for display only.
    low, lo_m = certify_lower(return_bound=True)
    up, up_m = certify_upper(return_bound=True)
    lo_c = (lo_m / 2).lower()
    up_c = (up_m / 2).upper()
    published = [_round_down(lo_c, 9), _round_up(up_c, 9)]
    if not Fraction(published[0]) <= _exact_fraction(lo_c) <= _exact_fraction(up_c) <= Fraction(published[1]):
        raise RuntimeError("published endpoints do not enclose the certified bounds")
    cert = {
        "constant": "C* = m*/2, m* = min ||sigma'''/6 + alpha x sigma'' + delta sigma' + beta||_inf on [-1,1]",
        "arb_precision_bits": ctx.prec,
        "lower": low,
        "upper": {**up, "params": {k: str(v) for k, v in PARAMS.items()}},
        "C_star_interval": [(lo_m / 2).str(12), (up_m / 2).str(12)],
        # AUD-C09: decimal endpoints rounded outward from the certified balls
        "C_star_published": published,
        "dependencies": _versions(),
    }
    OUT.write_text(json.dumps(cert, indent=2))
    print(json.dumps(cert, indent=2))


if __name__ == "__main__":
    main()
