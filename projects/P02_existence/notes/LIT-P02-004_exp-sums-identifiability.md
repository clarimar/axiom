# LIT-P02-004: Bestehorn 1979, Verfürth 1982, Vlačić–Bölcskei 2022, Goebbels 2020 (and a review of Karlin 1968)

Status: 2026-12-19. Read in full from the PDFs supplied by the researcher. Page numbers are the journal
pagination. None of the five contains the results of CON-001 (optimal rate, constant C*, rigidity of
approximating sequences).

## Bestehorn (1979), J. Approx. Theory 26:232–248 (in German)

Topic: existence of best Chebyshev approximation by sums sum P_i(x) e^{Q_i(x)}, with polynomial exponents Q_i.

| Item | Page | Content |
|---|---|---|
| Satz 1 | 235 | annihilating operator prod (D - Q_i')^{s_i}, a product of first-order factors |
| Satz 2 | 238 | the family is the intersection of the kernels of the permuted operators (the factors do not commute) |
| Lemma 7 | 240 | merging exponents Q_il -> Q give a limit D* e^Q with a polynomial factor; the analogue of our merging pair |
| Satz 3 | 241 | zero counting via Rolle |
| Satz 4 | 243 | compactness: a bounded sequence has a subsequence that converges pointwise off a finite exceptional set Z, and uniformly on closed intervals avoiding Z, to an element of the family |
| Korollar 1 | 247 | existence of best approximation |

Relevance: a methodological precedent for two of our tools.
- Limits of kernels of annihilating operators lie in the kernel of the limit operator (Lemma E).
- Work away from finitely many exceptional points (the transition points in Prop. A.5).

Our setting differs. A sigmoid network is not of the form sum P e^Q; it is a ratio N/D of exponential sums, with N
unbounded in general. That is why we normalize D.

## Verfürth (1982), J. Approx. Theory 34:306–323

Topic: the number of local best approximations by (extended) exponential sums E_n.
- Lower bound c_n >= 2 + (n-1)(n-2)/2 (Thm 2.5, p. 315).
- An exponential lower bound (Thm 3.2, p. 317).
- A function with three global best approximations in E_3 (Thm 5.1, p. 321).

Relevance: low. It is classical nonlinear Chebyshev theory (sign classes, Braess's standard construction).
- Lemma 2.3 (pp. 311–313) uses compactness of bounded sequences in E_N with bounded spectra, citing de Boor
  1969. This is the classical form of our Lemma P.
- It gives the bibliographic data of de Boor 1969 (ref. 7): in Schoenberg (ed.), "Approximations with Special
  Emphasis on Spline Functions", Academic Press, pp. 157–183.

## Vlačić and Bölcskei (2022), Constr. Approx. 55:173–224 (open access)

Topic: identifiability. Does the map determine the network, up to isomorphism and the no-clones condition?
- Thm 1 (p. 178) and Thm 2 (p. 179): for a constructed meromorphic nonlinearity
  sigma = C + sum_s c_s tanh(pi(x - s)), uniformly close to a given sigmoid, networks of any depth are identifiable
  and their maps are linearly independent.
- p. 176: the key idea goes back to Fefferman (1994). The weights are encoded in the geometry of the singularities
  of the analytic continuation of the network map; the poles of tanh lie on lines i(n + 1/2).
- Lemma 3 (p. 193): natural domains are complements of closed countable sets.
- Sect. 5: imaginary period and the "self-avoiding" property of the poles.

Relevance: a methodological precedent for our pole arguments. These are Lemma 3 (independence via poles at
i pi), the odd-weight exclusion, and the pole matching in Sect. 6 of the proof. Their "clone pairs" (Def. 5,
p. 177) are the exact version of our merging pair.

The difference is the question asked. Identifiability concerns exact equality of maps. CON-001 concerns limits:
sequences converging to a target that is not a network, the closure, rates and constants. The paper says nothing
about approximation, closure or parameter growth. Its theorems are for constructed nonlinearities, not for the
logistic function itself. For one hidden layer and the logistic/tanh, identifiability goes back to Sussmann (1992)
and Albertini–Sontag–Maillot (1993).

New leads (from its references, not yet checked): Sussmann 1992; Albertini, Sontag, Maillot 1993;
Fefferman 1994.

## Goebbels (2020), Results Math. 75(3):109 (open access, 35 pp.)

Topic: sharpness of error bounds for best approximation by n-neuron networks as n -> infinity (width, not
parameter size), via a nonlinear quantitative uniform boundedness principle.
- Theorems 1–2 (pp. 9–11): direct estimates in moduli of smoothness.
- Theorem 3 (p. ~15): the adapted uniform boundedness principle.
- Corollaries 1–6: counterexamples for splines, arctan, the logistic function (Cor. 4–5, pp. 27–29, via VC
  dimension) and ELU.

**Important for anteriority (pp. 23–24, eq. (50)).** For a sum of logistic functions sum a_k/(1 + e^{-c_k}e^{-b_k x}),
"using a common denominator, the numerator is a sum of type sum alpha_k kappa_k^x". Goebbels counts its zeros
with Tossavainen (2007) and concludes that sums of n logistic functions can have exponentially many zeros. **This
is the identity Phi = N/D of our proof (eq. (1)). The identity is elementary and has been used before, for
zero counting.** What we add is a different use of it: limits of N via annihilating operators (Lemma E), and
pole matching of sigma' D_*. We should not present eq. (1) itself as new.

Also noted:
- p. 24: (d/dc) softplus(bx + c) = sigma(bx + c). Sums of logistic functions are therefore limits of difference
  quotients of 2n softplus neurons. This is the difference-quotient mechanism behind the witness sigma'
  (Girosi–Poggio, Mahan et al.), at the level of n -> infinity.
- p. 28: with uniform scaling (all b_k equal) the number of zeros drops from 16n - 2 to 4n - 1.

Nothing here on approximation with a bounded parameter norm at fixed width, closures, or the structure of
approximating sequences.

New leads: Maiorov–Meir 2000 (Adv. Comput. Math. 13:79–103); Maiorov–Ratsaby 1999 (Constr. Approx. 15:291–300);
Tossavainen 2007 (Math. Mag. 80:290–294, zeros of sums alpha_k kappa_k^x).

## Karlin (1968): the file is not the book

The supplied PDF is a one-page **book review** by A. Erdélyi, Proc. Edinburgh Math. Soc., p. 110,
doi:10.1017/S0013091500009305. It confirms the bibliographic data (Stanford University Press; Oxford
University Press, London, 1968; xi + 576 pp.) and summarizes the chapters. It contains none of the theorems.
The book itself is still needed only if extended sign-regularity (Braess VII.1B) is used beyond what Braess states.
