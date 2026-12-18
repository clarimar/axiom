# LIT-P02-001: guided reading of Petersen, Raslan and Voigtlaender (2021)

Reference: `petersen` in `bibliography/referencias.bib` (Found. Comput. Math. 21, 375-444).
Purpose: decide how much of Lemma A (QST-P02-002) and CON-001 is already in the literature.
Status: read in full from the PDF (arXiv:1806.08459v3, 51 pages) on 2026-12-17; statements and page numbers
below checked against the text. Page numbers refer to the arXiv v3 PDF.

## Levels of results to look for

| Level | Result sought | Our object | Found in the paper? (section, theorem) |
|---|---|---|---|
| N1 | Non-closedness of the class | CTRL-004 | **Yes.** Thm 3.3 (ii), p. 9: not closed in C([-B,B]^d) if N_{L-1} >= 2 and rho is bounded, analytic, not constant; Cor. 3.4 (2), p. 10: covers the sigmoid. In L^p: Thm 3.1, pp. 8-9, Cor. 3.2, p. 9 (bounded rho: N_{L-1} = 1 suffices). **Earlier:** Girosi-Poggio 1990, Prop. 4.1, cited on p. 6: shallow logistic networks lack the best approximation property in C(Omega) and are not closed. |
| N2 | Existence of divergent parameter sequences | CTRL-004 (3) | **Yes, in general form.** Sec. 3.3, p. 10 (discussion after Prop. 3.5, not a numbered result): if f has no best approximation, every approximately minimizing sequence has total norm -> infinity. Prop. 3.6, p. 11: the same for empirical-risk minimizers, in probability. Thm 4.2, p. 12: inverse instability (scaling norm -> infinity). |
| N3 | Characterization of the elements of the closure | Lemma A, input | **No** for sigmoids: only witnesses outside the class. Closedness for two-layer PReLU: Thm 3.8, p. 12 (proof App. D.8, pp. 40-47); for ReLU with bounded scaling weights: Prop. 3.7, p. 12. |
| N4 | Classification of the sequences converging to a given element of the closure | Lemma A | **No** for smooth activations. Closest technique: proof of Thm 3.8 (normalize rows, extract subsequences in [-inf, inf], classify neurons whose singularity hyperplanes leave the domain as eventually affine, Steps 1-7). Piecewise-linear only. |
| N5 | Quantitative rates of convergence | CON-001 | **No.** Closest: Prop. 4.1, p. 12 (Lip(R(Phi)) <= C ||Phi||_scaling^L); Prop. B.3, p. 19 (scaling C >= C0 = (B+L)/delta to approximate the identity). |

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

## Witness for the analytic case (proof of Thm 3.3 (ii), App. D.3.2, pp. 33-34)

F(x) = rho(x_1) + rho'(x*) x_1 with rho'(x*) != 0, approximated by
rho(x) + n [rho(x* + x/n) - rho(x*)]: two neurons, inner weights (1, 1/n), biases (0, x*), outer weights (1, n),
output bias -n rho(x*). For d = 1 and L = 2 this is a network of the class (1, 2, 1) itself (no composition needed).
F is not in the class because, by analyticity, a realization on Omega extends to R^d, and F is unbounded while
every network with bounded rho is bounded. By the same construction with general inner and outer parameters, the
C([-1,1])-closure of N_2 contains c0 + c1 sigma(w x + b) + c2 x (our generalization, not stated in the paper).

Witness for C^1 \ C^infinity activations (App. D.3.1, pp. 32-33): lambda rho'(lambda x) via the difference quotient
n [rho(lambda(x + 1/n)) - rho(lambda x)] (a merging pair). The derivative witness is used there only because rho'
lacks the regularity of the class; for analytic rho the paper does not use it.

## Other details checked

- Sec. 1.3, p. 5, says continuity and failure of inverse stability need only "Lipschitz and not constant";
  Thm 4.2, p. 12, assumes "Lipschitz, but not affine-linear" and N_1 >= 3. Cite Thm 4.2.
- Norm used throughout: ||Phi||_total = max_l ||A_l||_max + max_l ||b_l||_max (p. 3), not Euclidean.

## Leads found in the related-work section (p. 6)

- Girosi, Poggio (1990), Networks and the best approximation property, Biol. Cybern. 63(3), 169-176, Prop. 4.1:
  logistic shallow networks lack the best approximation property in C(Omega), and the proof shows non-closedness.
  **Must be read next: its witness may be sigma' via a difference quotient, which would make CTRL-004's witness
  classical.**
- Kainen, Kurkova, Vogt (1999), Approximation by neural networks is not continuous, Neurocomputing 29, 47-56:
  the best-approximation map is discontinuous even when it exists.
- Kainen, Kurkova, Vogt (2000), Best approximation by Heaviside perceptron networks, Neural Netw. 13(7), 695-697.

## Consequences for AXIOM

- **CTRL-004 is not literally in this paper.** The paper proves non-closedness for the sigmoid with a different
  witness (sigma + c x, unbounded) and a different argument (boundedness). Our witness sigma' (a merging pair,
  difference quotient in the bias) and the pole-order argument are not there, as far as this reading shows.
  CTRL-004 stays a control (the non-closedness phenomenon is known), but its reference must say "non-closedness
  known [petersen, Thm 3.3]; witness sigma' and pole-order proof: our reconstruction".
- **The paper's witness is exactly the degeneration A.3 of Lemma A** (inner weight -> 0 with amplified outer
  weight). For N = 2 on [-1,1] it shows that the closure of N_2 contains c0 + c1 sigma(w x + b) + c2 x.
  Excluding it is easy by pole matching: sigma' has a double pole at i pi, every element of that family has at
  most simple poles plus an entire part. The same argument excludes quadratic and other polynomial limits.
- **Lemma A (N4) and CON-001 (N5) are not in this paper.** This is evidence for originality only with respect to
  this reference; a systematic anteriority search (A2) is still required before any novelty claim. The norm in
  CON-001 is Euclidean on parameters; the paper's ||.||_total is a max-norm, so any comparison must convert.
- **The proof of Thm 3.8 is a template for Lemma A.** Its Step 2 (subsequences with biases in [-inf, inf]) and
  Step 4 (neurons whose singularity sets leave the domain become eventually affine) correspond to our A.4/A.5
  (saturating and steep neurons). For analytic sigma the "singularity hyperplane" role is played by the complex
  poles (i pi (2k+1) - b)/w, which approach the real axis exactly when w -> infinity.

