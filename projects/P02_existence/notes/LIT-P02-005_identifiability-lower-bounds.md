# LIT-P02-005: Fefferman 1994, Albertini–Sontag–Maillot 1993, Maiorov–Meir 2000; lead Williamson–Helmke 1995

Status: 2026-12-19. PDFs supplied by the researcher. None contains the results of CON-001.

## Fefferman (1994), Rev. Mat. Iberoam. 10(3):507–555, doi:10.4171/RMI/160

Scanned PDF (no text layer). Read as images:
- pp. 507–518: introduction, sketch of the method, Sect. I statements;
- pp. 553–555: end of the proof and references.

**Not read:** pp. 519–552 (technical proof, Sects. II–IV).

What it contains:
- Theorem I.B.1 (p. 516) and its reduction, Theorem I.B.9 (pp. 517–518). Uniqueness: for sigma = tanh(x/2) and
  multilayer nets under generic conditions ((12), (13), p. 509: nonzero thresholds of distinct modulus,
  weight ratios not equal to p/q with q <= 100 D^2), equal output maps imply isomorphic nets.
- Method (pp. 509–512): continue the output map analytically. Poles of sigma lie at (2m+1) pi i. Layer-1 nodes have
  poles on arithmetic progressions ((16), p. 510), and the weights and thresholds are read off from these.
  Deeper layers produce accumulation points of poles ((15), (20)). The singular sets Sing(l) encode the depth.
- p. 513: credits Sussmann (1992) and Albertini–Sontag for one hidden layer; "the proof in [Su] uses complex
  variables".

Relevance: the origin of the "singularities encode the weights" method that we use (pole matching), here for exact
equality of maps. Nothing on approximation, closures, limits or rates. Our sigma is the logistic,
sigma = (1 + tanh(x/2))/2, so its poles are the same set (2m+1) pi i.

## Albertini, Sontag, Maillot (1993), in R. J. Mammone (ed.), Artificial Neural Networks for Speech and Vision, Chapman and Hall, pp. 113–125

Read in full (13 pp.).
- Def. 2.1 (pp. 3–4): the independence property (IP). 1, sigma(b_1 x + beta_1), ..., sigma(b_l x + beta_l) are linearly
  independent whenever (b_i, beta_i) != +-(b_j, beta_j).
- Lemma 2.2 (p. 4): IP implies uniqueness up to sign flips and permutations.
- p. 8: for tanh with equal b_i, the substitution z = e^{-2x} reduces to rational functions and residues. They cite
  Williamson–Helmke [16] as carrying this "much further into deeper questions of approximation theory".
- **Theorem 1 (pp. 8–9):** if sigma extends analytically to a strip |Im z| <= lambda minus two singularities z0 and
  conj(z0) on its boundary, then sigma satisfies IP. Proof: take a dependence relation of minimal length, normalize
  the neuron with the largest |b|, divide by sigma(z) and let z -> z0.
- **This is the precedent of our Lemma 3 (independence via the pole at i pi) and of the pole arguments in
  Sect. 6 of the proof.**
- Sect. 3: recurrent nets.

## Maiorov and Meir (2000), Adv. Comput. Math. 13:79–103, doi:10.1023/A:1018993908478

Read in full. Approximation of Sobolev classes W^{r,d}_p by H_n(phi) (n neurons, d inputs), with n -> infinity.
- Upper bound n^{-r/d + eps} via Radon and wavelet transforms (Thms 1–2, pp. 92–93).
- Lower bounds c (n log n)^{-r/d}: for piecewise polynomial phi (Thm 4, p. 99) and for the logistic function
  (Thm 5, p. 99).
- For the logistic function, Lemma 8 (p. 100) writes the network values on a grid as **rational functions** of
  t = e^{-a/m}, tau = e^{-b}, and counts sign patterns (Warren). This is again the common-denominator idea.

Relevance: low. Width-asymptotics; no parameter budget at fixed width, no closures.

## Williamson and Helmke (1995), IEEE Trans. Neural Networks 6(1):2–13, doi:10.1109/72.363455 (read 2026-12-19)

Obtained through IEEE Xplore (licensed copy; kept privately, not in the repository).

**Scope (p. 3).** SISO, one hidden layer, continuous sigmoids. Thresholds and output weights are free, but there are
"no input weights". The authors say they restrict to this class because it is where they could obtain results:
"The above questions for more complex networks remain open."

**Results.**
- **Sect. III.** Exponential/rational reparametrization phi(x) = e^x r(e^x) (Thm 3.1).
  - Uniqueness of minimal representations up to permutation (Cor. 3.2).
  - The generalized classes R_n and C_n (real and complex), described by **derivatives** sum_{i,j} c_ij sigma^{(j)}(x - a_i)
    (Thm 3.5).
- **Sect. IV, sup norm.**
  - Example 4.1: no best approximation in R_n^0.
  - **Example 4.2: (sigma(x - a + eps) - sigma(x - a))/eps -> sigma'(x - a), which is not in R_m^0 for any m.** This is
    the Girosi–Poggio witness, with unit input weights.
  - Corollary 4.9: R_n and C_n are closed, and are in fact the closures.
  - Theorem 4.8: existence sets.
  - Theorem 4.10: unique best approximant in C_n.
  - Alternation characterization via rational approximation (Thms 4.19–4.20, Cor. 4.24).
- **Sect. V:** existence in L^2 (Thm 5.1).
- **Sect. VI:** Padé approximation.
- **Sect. VII (Conclusions):** networks "with input layer weights" are deferred to Helmke–Williamson, MCSS 8 (1995)
  27–49 (their ref. [15]).

**Comparison with CON-001.**

| Question | Williamson–Helmke 1995 | CON-001 |
|---|---|---|
| inner weights | fixed = 1 (translates only) | free |
| closure of the n-neuron set | characterized (derivatives sigma^{(j)}(x - a)) | not characterized in general; only sequences converging to sigma' |
| sigma' as a limit | yes (Example 4.2) | yes, and *every* approximating sequence has this form after normalization (Thm 2) |
| existence/uniqueness of best approximation | yes, in the closure | not addressed |
| parameter budget, rates, constant | no | R^{-2} rate and C* |

Consequence for novelty: the closure description and existence theory for unit input weights are theirs, and
the sigma' example is classical. CON-001 differs in three ways:
1. inner weights are free;
2. it gives the quantitative budget/error relation;
3. it proves a rigidity statement. With free weights, near-sigma' approximants are forced back to w = 1 and
   b = 0, i.e. into the unit-weight situation that Williamson–Helmke describe.

## Helmke and Williamson (1995), Math. Control Signals Systems 8:27–49 (read 2026-12-19)

The full version of the NIPS paper (23 pp., text layer). The main result is Thm 5.1 (realization): sigma-realizations
c sigma(xI + A) b, uniqueness via "l.i. generating" activations (Thm 4.4), and local uniqueness on
Omega = {|Im z| < pi} for the logistic (Thm 4.7, Lemma 4.8). Sect. 6: Jordan forms. Expanding (6.2) gives exactly
the derivative family sum c_ij sigma^{(j-1)}(x + z_i).

**Input weights** (Sect. 2.1, pp. 31–32): the generalization to sum c_i sigma(b_i x - a_i) is written formally as
c sigma(xE + A) b, a pencil whose "transfer function" c(xi I - xE - A)^{-1} b is a rational function of two variables.
The authors write that "the system theoretic interpretation of such transfer functions in the context of neural
networks is left as an open question" (p. 32). There are **no existence, closure or approximation results with
input weights**.
- p. 28: "to a lesser extent (1.3)".
- Conclusions (Sect. 7): open problems are partial realizations and Padé approximants.

So the extension announced in Williamson–Helmke 1995 is a parametrization only. The free-weight closure
question, which is the setting of CON-001, remains untreated in this line of work.

New leads from its references:
- Barrar and Loeb 1973: read 2026-12-20, see below.
- Blackmore, Williamson and Mareels 1996: read 2026-12-20, see below.

## Helmke and Williamson (1993), NIPS 5, pp. 623–630 (read in full, 2026-12-19)

The conference summary of the IEEE paper ("all proofs have been omitted", p. 624).

**Setting.** Translates only: sum c_i sigma(x - a_i), eq. (1.1). The case sum c_i sigma(b_i x - a_i) is mentioned (1.3), but
only as related to "rational functions of two variables", with details deferred to the full version (Sect. 6).

**The generalized representation** phi(x) = c sigma(xI + A) b, defined by a contour integral (Sect. 2, (2.1)–(2.3)).
- A diagonal gives sums of translates.
- Jordan blocks of A give derivatives sigma^{(k)}(x - a), i.e. the extended gamma-polynomials of Braess VII for
  the one-parameter kernel sigma(x - a). This is the natural closure for unit input weights.

**Results.**
- Existence of sigma-realizations: a Hankel/Loewner condition (Cor. 3.2–3.3, pp. 626–627).
- Uniqueness via "Haar generating" activations (Thm 4.4, p. 628).
- Remark (p. 628): the logistic function is not Haar generating of order > 2 on all of C, because
  sigma(x + 2 pi i) = sigma(x - 2 pi i).
- Lemma 4.8: it is Haar generating on the strip |Im z| < pi.
- Corollary 5.2 (p. 630): uniqueness of minimal sums sum c_i sigma(x - a_i) with |Im a_i| < pi.

**No approximation rates, no parameter budget, no free inner weights.** So the expectation for the IEEE paper
is confirmed: it treats existence of best approximation for unit input weights (a one-parameter kernel, the
setting of Braess VII). The free-weight case, which is that of CON-001, is at most mentioned. The IEEE paper
must still be read for its existence (closure) theorem.

## Barrar and Loeb (1973), J. Analyse Math. 26:243–254, doi:10.1007/BF02790432 (read in full, 2026-12-20)

**Setting.** Sums sum_j beta_j gamma(t_j, x) of a one-parameter kernel gamma(t, x), analytic in t (Hobby–Rice).
They are rewritten as a contour integral (1/2 pi i) oint C(z)/A(z) gamma(z, x) dz, with A monic of degree n
(eq. (2)). Coalescing roots t_j give derivatives gamma^{(j)}(t, x) (eq. (7)); complex roots give phase-shifted
real and imaginary parts.

**Results.**
- Thm 1: the extended family is varisolvent of degree n + N, provided the spans T_p are Haar for p <= 2N.
- Thm 2: for gamma(z, x) = e^{zx} on [0,1], the Haar condition holds on the strip |Im z| < pi.
- Closing remark: the Cauchy family 1/(x + lambda) embeds in the rationals the same way.

**Relation to CON-001.**
- This is the classical source of the contour-integral closure that Helmke–Williamson use (c sigma(xI + A) b),
  with gamma(t, x) = sigma(x - t). It confirms that the unit-weight closure is a one-parameter construction.
- The strip |Im z| < pi parallels Helmke–Williamson's Lemma 4.8 for the logistic, and our poles at i pi (2m+1).
  It is an analogy only: their strip comes from the Wronskian of e^{zx}, not from the logistic poles.
- No second parameter per term (no input weight), no rates, no constants. Not a precedent for Theorems 1–2 of
  CON-001. Cited in the proof's literature paragraph as the origin of the closure construction.

## Blackmore, Williamson and Mareels (1996), J. Math. Systems Estim. Control 6(2):231–234 (printed summary; full paper 18 pp. electronic) (read in full, 2026-12-20)

**Setting.** Online gradient descent for learning a decision region {x : f(a, x) > 0} with an arctan-squashed
cost (Algorithm 2.2). Convergence conditions from the companion paper ("Learning nonlinearly parametrized
decision regions", JMSEC 6(1), 1996): no non-global local minima (C3) and no attractor at infinity (C4).

**Results.**
- Sufficient conditions via directional derivatives along rays to the true parameter (Thms 3.2, 3.6–3.8).
- Examples: half spaces with three parametrizations. The third, f3 = (a^T x + 1) exp(-(a^T x + 1)^2), appears to
  produce an attractor at infinity (Fig. 1, numerical only; not proved, p. 11). Stripes and intersections of
  two half spaces have no attractor at infinity under uniform sampling.

**Relation to CON-001.** None of substance. It concerns classification and training dynamics, not
approximation; there is no closure, no sigma' target, no rate. The only link is the informal remark that
parameters may drift to infinity in neural network training. Not cited in the proof.
