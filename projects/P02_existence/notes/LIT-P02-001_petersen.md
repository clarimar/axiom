# LIT-P02-001: guided reading of Petersen, Raslan and Voigtlaender (2021)

Reference: `petersen` in `bibliography/referencias.bib` (Found. Comput. Math. 21, 375-444).
Purpose: decide how much of Lemma A (QST-P02-002) and CON-001 is already in the literature.
Status: first reading done 2026-12-17 (arXiv:1806.08459v3, read through a summarizing fetch tool; theorem numbers and statements below must be confirmed against the PDF before they are cited in a manuscript; the last ~30k characters, part of Appendix D, were not read).

## Levels of results to look for

| Level | Result sought | Our object | Found in the paper? (section, theorem) |
|---|---|---|---|
| N1 | Non-closedness of the class | CTRL-004 | **Yes.** Thm 3.3 (ii): not closed in C(Omega) for bounded, analytic, non-constant activation with last hidden width >= 2 (covers the logistic sigmoid); Cor. 3.4. In L^p: Thm 3.1, Cor. 3.2. |
| N2 | Existence of divergent parameter sequences | CTRL-004 (3) | **Yes, in general form.** Sec. 3.3 / Prop. 3.6: if no best approximation exists, approximating (or empirical-risk minimizing) parameter sequences have total norm -> infinity. Thm 4.2: inverse instability (scaling weights -> infinity). |
| N3 | Characterization of the elements of the closure | Lemma A, input | **No** for sigmoids: only specific witnesses outside the class. Closedness proven for two-layer PReLU (Thm 3.8). |
| N4 | Classification of the sequences converging to a given element of the closure | Lemma A | **No.** Divergence modes are not classified for smooth activations; the proof of Thm 3.8 normalizes neurons for PReLU only. |
| N5 | Quantitative rates of convergence | CON-001 | **No.** No error-versus-parameter-size rates; Prop. 4.1 (Lipschitz constant <= C ||Phi||^L) and Prop. B.3 (scaling must exceed C0 to reach a given accuracy) are the closest. |

A characterization of the closure (N3) does not by itself give N4.

## Questions

1. Does the paper characterize the closure, or only prove non-closedness?
2. Does it cover the logistic sigmoid (which hypotheses on the activation)?
3. Is there a complete classification for width two?
4. Are sequences with inner and outer weights diverging simultaneously considered?
5. Are there quantitative estimates in terms of the parameter magnitude?
6. Do the results determine the asymptotic shape of near-optimal sequences?

## Answers to the questions

1. Non-closedness only; no characterization of the closure for smooth activations.
2. Yes: logistic sigmoid covered by Thm 3.3 (ii) (C) and Thm 3.1 / Cor. 3.2 (L^p).
3. No classification for width two.
4. Not for smooth activations. The witness of Thm 3.3 (ii) uses inner weight -> 0 with outer weight and bias -> infinity (see below), not simultaneous inner/outer divergence of a merging pair.
5. No quantitative rates in terms of parameter magnitude.
6. No.

## Witness for the analytic case (proof of Thm 3.3 (ii), App. D.3.2)

F(x) = rho(x_1) + rho'(x*) x_1 with rho'(x*) != 0, approximated by
rho(x) + n [rho(x* + x/n) - rho(x*)]: two neurons, inner weights (1, 1/n), biases (0, x*), outer weights (1, n),
output bias -n rho(x*). F is not in the class because, by analyticity, a realization on Omega extends to R^d,
and F is unbounded while every network with bounded rho is bounded.

## Consequences for AXIOM

- **CTRL-004 is not literally in the paper.** The paper proves non-closedness for the sigmoid with a different
  witness (sigma + c x, unbounded) and a different argument (boundedness). Our witness sigma' (a merging pair,
  difference quotient in the bias) and the pole-order argument are not there, as far as this reading shows.
  CTRL-004 stays a control (the non-closedness phenomenon is known), but its reference must say "non-closedness
  known [petersen, Thm 3.3]; witness sigma' and pole-order proof: our reconstruction".
- **The paper's witness is exactly the degeneration A.3 of Lemma A** (inner weight -> 0 with amplified outer
  weight). For N = 2 on [-1,1] it shows that the closure of N_2 contains c0 + c1 sigma(w x + b) + c2 x.
  Excluding it is easy by pole matching: sigma' has a double pole at i pi, every element of that family has at
  most simple poles plus an entire part. The same argument excludes quadratic and other polynomial limits.
- **Lemma A (N4) and CON-001 (N5) are not in this paper.** This is evidence for originality only with respect to
  this reference; a systematic anteriority search (A2) is still required before any novelty claim.

