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

## Lead of first priority: Williamson and Helmke (1995)

R. C. Williamson and U. Helmke, "Existence and uniqueness results for neural network approximations",
IEEE Trans. Neural Networks 6(1):2–13 (1995), doi:10.1109/72.363455. Found from ref. [16] of
Albertini–Sontag–Maillot. **Not read.** According to its abstract:
- single input, single hidden layer, continuous sigmoidal activations, **no input weights**, thresholds and output
  weights free;
- existence and uniqueness of best approximation on an interval, in L^2 and uniform norms;
- a reparametrization by rational functions of one variable, and Padé approximation.

Why it matters: it is the closest known prior work on **existence of best approximation, i.e. closure, for
sigmoid networks**. It covers the case w_i = 1 fixed, which is a one-parameter kernel in the sense of Braess VII.
CON-001 has free inner weights w_i. Its treatment of closures must be read before any novelty claim.

Related: U. Helmke and R. C. Williamson, "Rational parametrizations of neural networks", NIPS 5 (1992),
pp. 623–630; it also mentions sum c_i sigma(b_i x - a_i). Not read.
