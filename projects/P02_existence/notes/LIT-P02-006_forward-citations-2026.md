# LIT-P02-006: forward citations (Williamson–Helmke 1995, Barrar–Loeb 1973, Petersen et al. 2021); recent work 2026

Read 2026-12-20. Lists from Semantic Scholar (not Scopus): 54 citations of williamson1995, 9 of barrar1973,
first page (100) of petersen. Mahan 2021 citations: query failed, still pending. PDFs in Dropbox
/axiom/literatura/ (not in the repo).

**Summary for CON-001 (revised 2026-12-20 after AI-assisted external review, see the last section).**
- Theorem 2 (rigidity): **fully anticipated** by Bioli et al. 2026, Prop. 3.7 (including Step 3 of its proof)
  and Prop. 2.3. All seven conclusions follow, even under L^1 convergence. The derivation is below.
  The self-contained proof is kept, without an originality claim.
- Theorem 1 (lim R^2 E_2(R) = C*): close precedent in Fernández 2026, but not equivalent. His result is a
  sharp law for the **excess energy** (its first-order contribution in the collision-opening direction is strictly positive, Remark 3.4; u* != g alone would not guarantee this), for translated kernels in
  H^m(R) with a bound on the outer weights. Ours is a law for the **uniform error itself**, with free inner
  parameters and a bound on all parameters. sigma is not in L^2(R), so his theorem does not apply to our
  architecture. For g = K' he gives analytic expansions for particular symmetric families, with no global
  optimality.
- Zuazua 2026: an **analytic** rate for one family, ||q_h - G'||_{H^1}^2 = C_G h^4 + O(h^6) (eq. (21)), with
  weights ~ h^{-1}. Not only numerical. No lower bound over all configurations.
- sigma' in the closure with free weights: Gori, Scarselli and Tsoi 1998, Corollary 1.
- Possible contribution of CON-001: the global lower bound and the exact constant C* (with the alpha x sigma''
  term from the free inner weight), certified. Not the collision mechanism, not the rigidity.

## Bioli, Gonnella, Marcati and Pichi, "Irreducible shallow tanh neural networks are a manifold", arXiv 2611.30553v1 (23 Nov 2026), 29 pp.

**Main results.**
- Thm 1.5: irreducible shallow tanh networks form a smooth embedded submanifold of W^{l,p}(Omega).
- Thm 1.6: L^p convergence to an irreducible network of the same width keeps the parameters bounded.
- Remark 1.9: everything carries over to the logistic sigmoid through sigma(t) = (1 + tanh(t/2))/2.

**The part that matters for CON-001 (Section 3.1, pp. 7–17).**
- Lemma 3.3: the divided-difference expansion of a cluster of neurons with a common centre (w*, b*). Its
  error is C delta max ||N_q||. Example p. 8: (tanh((1+h)t) - tanh t)/h -> t tanh'(t), error |h| R^2/2.
- Lemma 3.6 (degenerate neurons, w -> 0 or w, b -> infinity): multiply by the common denominator
  D_m = prod(1 + e^{-2 eps_j u_j}), giving exponential sums. Limits of exponential sums are extended
  exponential sums (Lemma 3.5, via Braess 1986, Ch. VI, Thm 2.3).
- Prop. 3.7 (local structure of one-dimensional limits): every L^1 limit of n-neuron networks equals, on a
  subinterval J, an extended exponential sum F plus sum_K sum_{q<|K|} N_q^K(t)/q! tanh^(q)(w_K t + b_K),
  where the clusters K have distinct centres and the N_q^K are polynomials of degree <= q.
  (i): the parameters converge to the centres, and sum_{j in K} a_j -> N_0^K.
- Prop. 2.3 (proof in App. A): x^alpha, x^alpha tanh^(j)(w_r x + b_r) and x^alpha e^{mu_s x} are linearly
  independent.

**Consequence for CON-001.**
- Apply Prop. 3.7 with n = 2 to the target sigma' = (1/4) tanh'(t/2) (from Remark 1.9). Prop. 2.3
  then forces one cluster of size 2 at the unit-weight centre with b -> 0, F = 0 and N_0 = 0.
- This is the first line of our Theorem 2 (w_i -> 1, b_i -> 0, merging). It also gives ||theta|| -> infinity
  (delta -> 0 with N_1 != 0). The finer statements are to check.
- Method overlap: their common denominator corresponds to our Phi = N/D (Section 4); their exponential-sum
  limits to our spectral escape lemma; their cluster expansion to our local expansion.
- They give no rates, no constants and no budget.
- Not cited in our earlier search record; posted before CON-001's proof (Dec 2026).

## Fernández, "Singular parameters and missing limits in neural PDE solvers", arXiv 2610.06770v1 (5 Oct 2026), 30 pp.

- Ex. 2.1: (tanh(x+eps) - tanh(x-eps))/(2 eps) -> sech^2 in H^m. Not representable, because sech^2 has a
  double pole at i pi/2 and finite tanh sums have only simple poles. This is our pole argument.
- Thm 3.1 / Remark 3.1 (deep tanh networks, H^m): convergence to a non-representable limit forces
  ||theta|| -> infinity. Along bounded hidden parameters, the outer weights diverge and Delta_deep -> 0
  (collision or a constant neuron).
- Thm 3.2: for P translates of K in H^m(R) (unit inner weights), the closure is exactly
  sum_q sum_{r<nu_q} w_{q,r} K^(r)(. - b_q) with sum nu_q <= P. The H^m analogue of Williamson–Helmke.
- **Thm 3.3 (p. 9).** For translates with unrestricted centres and every g in an open set U near a
  simple-collision state u_0 = a_0 K(.-c_0) + b_0 K'(.-c_0) + ...:
  lim_{R->infinity} R^2 [ inf_{||w||_2 <= R} J(u) - J(u*) ] = C in (0, infinity), with J = ||v - g||_H^2 / 2.
- Remark 3.4: C = l b^2/2 with l = < u* - g, (a/2) K'' + (b/6) K''' >_H.
- Exact derivative target (App. C.2, p. 28): for g = K' (Gaussian, H^1), the prescribed pair
  D_h = [K(.+h) - K(.-h)]/(2h) = K' + h^2 K'''/6 + O(h^4). The state error of the best symmetric branch is
  q/(2R^2), where q is K'''/6 corrected by K' terms. The text states that this numerical search
  "does not establish global optimality".

**Relation to CON-001 Theorem 1.**
- Same type of result (a sharp R^{-2} law with a K'''/6 leading term) and the same mechanism.
- Different setting: Hilbert norm; inner weights fixed at 1; budget on outer weights only; target off the
  boundary (an open set U), not the derivative itself. The exact-derivative case is numerical only.
- Our C* = (1/2) min ||sigma'''/6 + alpha x sigma'' + delta sigma' + beta||_inf is the uniform-norm,
  free-weight analogue (the x sigma'' term comes from the inner weight, which is absent in his model).

## Zuazua, "The Coercivity Gap in Neural PDE Solvers: Parameter Escape and State Convergence", arXiv 2606.04018v2 (27 Jun 2026), 32 pp.

- Prop. 4.1, Thm 4.2: q_h = (G(.+h) - G(.-h))/(2h) -> G' in H^1 (Gaussian G); G' is not in M_P for any P.
  Every minimizing sequence has ||Theta|| -> infinity.
- Table 1 (p. 14, numerical): weight norm ~ h^{-1}, state error O(h^2), energy gap O(h^4). An upper bound
  only; no lower bound, no constant. Section 5 has logarithmic state rates.
- Fernández 2026 builds on this paper (his reference [41]).

## Gori, Scarselli and Tsoi, "On the closure of the set of functions that can be realized by a given multilayer perceptron", IEEE Trans. Neural Netw. 9(6):1086–1098 (1998), doi:10.1109/72.728354

- Thm 1 / Cor. 1 (p. 1088): with free input weights v and bias b, the derivatives sigma^(i)(v^T x + b),
  i <= r, are in the closure of the r+1-neuron set (by divided differences, Lemma 2 in the Appendix).
  Example 1: (sigma(alpha x + x) - sigma(x))/alpha -> x sigma'(x) (Fig. 1).
- Remark p. 1087: approximating functions on the boundary of the closure needs parameters tending to
  infinity.
- Thm 4 (p. 1091): complete description of the closure, but only for arctan, one input and zero
  thresholds. The general case is called open.
- No rates. A precedent for sigma' in the closure with free weights; cited in the proof.

## Other papers read (abstracts and the relevant sections)

| key | content | relevance |
|---|---|---|
| pinkus1999 | survey; Cor. 3.6: closure of N_{k+1}(sigma) contains polynomials of degree k; derivative limits (Sect. 3) | background; no rates for sigma' |
| sontag1996 | countability/finiteness of critical points of least squares for analytic models, tanh networks | low |
| lindsey2026 | ReLU closure; shallow scalar ReLU closed in weighted sup norm; (2,3,2/1) not closed; "blow-up residue" | ReLU; analogous mechanism |
| martinet2026 | one-hidden-layer ReLU weakly closed in W^{1,p}; two layers not closed | ReLU only |
| kassing2026 | deep ReLU (2,2,1,1) fails best approximation for a continuous target | ReLU only |
| holler2026 (+ arXiv 2406.14936) | polynomial growth of the parameter norm for ReLU approximants | ReLU; growth, no lower bounds |
| dereich2023 | existence of optimal shallow ReLU networks; closure of the search space | ReLU only |
| le2023 | sparse ReLU: closedness and best approximation in the uniform norm | ReLU only |
| christof2022 | spurious local minima; ill-posed L^p best approximation | low |
| chatterjee2025 | non-identifiability as the distinguishing feature of networks | low |
| kranz2025 | gradient flows diverge to infinity (o-minimal); logistic/tanh included | dynamics; no rates for sigma' |
| lau2026 | divergence of gradient flow (output weights ~ t^{1/3}); quiver-moduli compactification | dynamics |
| grill2026 | monomial activations; boundary and singular points (algebraic geometry); abstract only, PDF was a web-page capture | low for sigmoids |
| li2024 (Li–Lu) | Tikhonov for function-and-derivative approximation (Barron norms) | low |
| li1998, prentice2011, li1996, mascioli1996 | RBF simultaneous approximation; RBF interpolation of f and f'; higher-order networks; rational approximants | low |
| blackmore1997 | decision regions by polynomials or networks | low |
| barrar1974 | splines with free knots as limits of varisolvent families (coalescence) | method background |
| barrar1976 | multiple zeros, optimal linear functionals (Numer. Math. 25:251–262) | low |
| kolumban1975 | nonlinear trigonometric approximation; only the Oberwolfach report 23/1973 abstract (p. "Kolumban") | low |

Wrong file in the upload: Deak et al., IET Wireless Sensor Systems 2014 (device-free localisation), unrelated.

## Theorem 2 from Bioli et al.: derivation (AI-assisted external review 2026-12-20, checked against both texts)

The derivation was proposed by an AI-assisted external review pasted into the session. I checked it line by line against
Bioli et al. (Prop. 3.7 and its proof, pp. 13–15) and against the definitions in CON-001_proof.tex, Section 1.
Checked by Claude, not by the researcher, so this does not raise the evidence level.

1. **Conversion.** sigma(t) = (1 + tanh(t/2))/2 gives A_i = c_i/2, W_i = w_i/2, B_i = b_i/2, s = c_0 + a/2
   (a = c_1 + c_2), and target sigma' = (1/4) tanh'(x/2). Our normalization (w_i >= 0) matches their
   w_{j,m} >= 0.
2. **One cluster.** By Prop. 3.7 and Prop. 2.3, any other configuration contradicts independence. The
   alternatives are a degenerate neuron, two singleton clusters, or a centre other than (1/2, 0). So both
   neurons form one cluster K with centre (W_K, B_K) = (1/2, 0), with F = 0, N_0^K = 0 and N_1^K = 1/4.
   Hence w_i -> 1, b_i -> 0.
3. **Coefficients.** By the definition in the proof of Prop. 3.7, N_{0,k} = A_1 + A_2 = a_k/2, so a_k -> 0.
   With v_i = (w_i x + b_i)/2 and the ordering K = (1, 2),
   N_{1,k} = A_2 (v_2 - v_1) = -(c_{2,k}/2)(omega_k x + h_k).
   Step 3 gives coefficientwise convergence to 1/4, so c_2 omega -> 0 and -c_2 h -> 1/2.
   Since c_2 = a/2 - c, with a -> 0 and h, omega -> 0: 2 c_k h_k -> 1 and c_k omega_k -> 0. So h_k > 0
   eventually, and omega_k/h_k = (c omega)/(c h) -> 0.
4. **Offset.** With all neurons in K, g_k - G_k = s_k, and F = lim s_k = 0. So c_0 + a/2 -> 0, hence c_0 -> 0.
5. Each subsequence has a further subsequence with these limits, so they hold for the whole sequence.
   ||theta|| -> infinity because c_k ~ 1/(2 h_k).

Definitions checked in the proof (line 72): omega = (w_1 - w_2)/2, h = (b_1 - b_2)/2 >= 0,
c = (c_1 - c_2)/2, a = c_1 + c_2. Hence c_2 = a/2 - c and v_2 - v_1 = -(omega x + h).

## Second AI-assisted external review (2026-12-20, on the 10-page version)

- It approves the framing of Section 9, subject to one correction. "u* != g, so the excess energy is linear"
  was imprecise, because the error could be orthogonal to u* - g. The text now cites Remark 3.4: the
  first-order contribution in the collision-opening direction is strictly positive.
- Editorial: Zuazua's expansion is now described as derived analytically. The status line on p. 1 now says
  A2 "is in progress and has not yet been completed". arXiv identifiers and the versions consulted were added
  to the three 2026 references.
- No change to the mathematics. Open: forward citations of Fernández, Mahan and Bioli; MathSciNet/zbMATH;
  a documented conclusion of A2; human verification (E4).
