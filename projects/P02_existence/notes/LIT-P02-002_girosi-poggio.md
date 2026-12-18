# LIT-P02-002: Girosi and Poggio on the best approximation property

Status: 2026-12-18.

- **Read in full from the PDF** (2026-12-18): MIT AI Memo 1164 (October 1989; DSpace reprint (c) MIT 1994,
  16 numbered pages), "Networks and the Best Approximation Property", https://dspace.mit.edu/handle/1721.1/6017.
  Page numbers below are the memo's printed numbers. PDF kept in Dropbox /axiom/literatura. The journal version,
  Biol. Cybern. 63(3), 169-176 (1990), doi:10.1007/BF00195855, was not seen; it may differ in detail.
- **Also received (wrong paper, same authors and year):** Poggio and Girosi, "Networks for Approximation and
  Learning", Proc. IEEE 78(9), 1481-1497 (1990). It only states the result and cites the memo/journal paper:
  p. 1487 (item 2) and p. 1493 ("Multilayer networks with sigmoid units do not have, however, the best
  approximation property that regularization networks have [50]"). No proof there. PDF kept in Dropbox
  /axiom/literatura.

## What the memo contains

| Question | Answer |
|---|---|
| Statement | Prop. 4.1 (Sec. 4.1, p. 6): sigma^m is not an existence set for m >= 2, via Prop. 3.1 (p. 4: every existence set is closed). |
| Class | Sigma_m = { sum_{i=1}^m c_i sigma(w_i . x + theta_i) }, one hidden layer, **no constant term c0**; worked with the logistic sigmoid. |
| Witness | f_delta(x) = (1/delta) [ sigma(w.x + theta) - sigma(w.x + theta + delta) ], sigma(z) = (1 + e^{-z})^{-1} (p. 6, checked on the page image), with stated limit g(x) = 1 / (2(1 + cosh[w.x + theta])) = sigma'(w.x + theta). Each f_delta has two neurons with equal inner weight, biases theta and theta + delta, outer weights +-1/delta. |
| Sign | **Erratum in the memo:** as printed, (1/delta)[sigma(u) - sigma(u + delta)] -> -sigma'(u), not +sigma'(u). Harmless (g and -g are both outside the class, and -f_delta is in sigma^m), but the stated limit has the wrong sign. Taxonomy: F04 (minor, conclusion unaffected). |
| Why the witness is not in the class | Not proved: "it is easily seen" that g is not in Sigma_m for all m >= 2. |
| Parameter divergence | Not discussed. |
| Rates | None. |
| Space | C[U], U subset of R^d, "unspecified norm"; the non-existence is said not to depend on the norm. |
| Generality claim | The authors say the result holds for "every other non trivial choice of nonlinear function" and deeper networks. Stated without proof and **false in general**: Petersen et al. (Thm 3.8) prove two-layer PReLU networks are closed in C, and note (p. 6) that Kainen et al. (2000) and their Thm 3.8 disprove this conjecture. |

## Lead for Lemma A: extended gamma-polynomials (Sec. 4.1, p. 6, and Sec. 5.1, p. 8)

The authors place non-closedness in classical nonlinear approximation theory: sums of a parametrized family
sum_i c_i gamma(t_i, x) ("gamma-polynomials") are not closed, and their closure, the *extended gamma-polynomials*,
adds derivatives of gamma with respect to its parameters (Braess 1986; Rice 1964, 1969; Hobby-Rice 1967;
de Boor 1969). For GRBF they say the closure "consist[s] of an appropriate number of derivatives of the Green's
function with respect to its parameters". This is exactly the shape of the limit family in Lemma A:
sigma, d sigma / d b = sigma', d sigma / d w = x sigma'. **Lemma A may be an instance, or a close relative, of the
classical theory of extended gamma-polynomials (and of exponential sums, its best-known case).** Reading Braess
(1986) and Hobby-Rice (1967) is now the priority for N3/N4 anteriority.

## Consequences for AXIOM

1. **CTRL-004's witness sigma' and its difference-quotient construction are classical** (Girosi-Poggio 1989/1990,
   Prop. 4.1). CTRL-004 is a control of a known result, now with its proper source.
2. **What CTRL-004 adds:** a proof of the step the memo leaves as "easily seen": sigma' is not in N_N for any
   finite N, **including a constant term**, by pole orders at i pi; and the divergence ||theta_n|| -> infinity of
   every minimizing sequence. Both are short and probably folklore; no novelty is claimed.
3. **N4 (Lemma A) and N5 (CON-001) are in neither paper.** Still only two references; the systematic
   anteriority search (A2) remains required. Natural next sources: Kainen-Kurkova-Vogt (1999, 2000) and the
   literature citing Girosi-Poggio 1990 and Petersen et al. 2021.
