# CON-001: conclusion of the systematic anteriority search (A2), 2026-12-21

Status: **closed** within its documented scope and limitations. The scientific conclusion and the formal
closure were approved by an AI-assisted external review (2026-12-21, two rounds); revisions A2-REV-001 to
004 and the residual checks are applied (Section 7). Under protocol 01, AI review does not raise evidence
levels; the researcher's validation (E4) is separate. This document closes A2 for CON-001 under protocol 01,
table of anteriority levels. A2 is required before declaring novelty or submitting a manuscript. AI review
does not raise evidence levels; approval of this conclusion is the researcher's decision.

## 1. Scope

The claims under test, as stated in docs/proofs/CON-001_proof.tex (rev. 2.2):
- **Theorem 1.** On the interval [-1, 1]: lim_{R->infinity} R^2 E_2(R) = C* > 0, with
  C* = (1/2) min_{alpha,delta,beta} || sigma'''/6 + alpha x sigma'' + delta sigma' + beta ||_inf.
  Here sigma is the logistic function and E_2(R) is the best uniform error on [-1, 1] for sigma' by two-neuron
  networks with an offset, all parameters free and a Euclidean bound R on the parameter vector.
- **Theorem 2.** Rigidity of every sequence converging uniformly on [-1, 1] to sigma', **after normalization
  by the symmetries of the parametrization** (neuron flips w_j >= 0, from sigma(-z) = 1 - sigma(z), and the
  permutation that gives b_1 >= b_2): w_i -> 1, b_i -> 0, ||theta|| -> infinity, a -> 0, c_0 -> 0,
  omega/h -> 0, 2ch -> 1. The limits depend on this normalization.
- Supporting elements: the identity Phi = N/D, the spectral escape lemma, pole matching, and the
  certificate CERT-001.

## 2. Sources and queries

| step | database / method | date | record |
|---|---|---|---|
| preliminary search (A1) | web search, arXiv, Semantic Scholar | 2026-12-18/19 | CON-001_2026-12-18.md; LIT-P02-001 to 005 |
| backward references (snowballing) | reference lists of the anchors | 2026-12-19/21 | LIT-P02-004/005; Q9, Q10 |
| forward citations | Semantic Scholar, OpenAlex, IEEE Xplore, ScienceDirect/Scopus | 2026-12-20/21 | LIT-P02-006; Q1–Q4, Q8, Q10, Q11 |
| keyword search | web search engine | 2026-12-20 | Q5 |
| subject search | zbMATH Open (3 queries, split by year) | 2026-12-21 | Q12–Q14c |

Anchors whose forward citations were checked:
- williamson1995: 54 (S2) and 37 (IEEE);
- helmke1995: via williamson1995;
- gori1998: 4;
- mahan2021: 14 (S2) and 5 (Scopus);
- petersen: 144 (S2) and 161 (OpenAlex, 155 retrieved);
- barrar1973: 9;
- bioli2026: 1;
- fernandez2026: 1.

The exclusion criterion E1 and the per-query details are in CON-001_2026-12-20_forward-citations.md.

## 3. Findings

| element of CON-001 | anteriority | sources |
|---|---|---|
| sigma' lies in the closure of two-neuron networks with free weights | **known** | gori1998 (Cor. 1); williamson1995 (unit weights, Ex. 4.2) |
| closure of unit-weight sums (derivatives at merging translates) | **known** | barrar1973; williamson1995; fernandez2026 (Thm 3.2, H^m) |
| identity Phi = N/D (common denominator) | **known, elementary** | goebbels2020 (pp. 23–24); bioli2026 (Lemma 3.6) |
| limits of exponential sums / spectral escape | **known** | bestehorn1979; braess1986, Ch. VI; bioli2026 (Lemma 3.5) |
| non-representability via double poles | **known** | fernandez2026 (Ex. 2.1); albertini1993 (singularity argument) |
| **Theorem 2 (rigidity), all seven conclusions** | **fully anticipated** | bioli2026, Prop. 3.7 (with Step 3) and Prop. 2.3; derivation in LIT-P02-006 |
| O(R^{-1}) upper bound by a forward difference | **known** | mahan2021 (Prop. 3.6, max-entry norm) |
| O(R^{-2}) upper bound by a centred difference | **known (particular families)** | zuazua2026 (eq. (21), Gaussians, H^1); fernandez2026 (Ex. 2.1) |
| sharp R^{-2} law with a K'''/6 constant | **close precedent, not equivalent** | fernandez2026, Thm 3.3 and Remark 3.4: excess energy, translated kernels in H^m(R), bound on the outer weights only |
| **Theorem 1**: global lower bound and exact constant C* for the uniform error, free inner parameters, Euclidean bound on all parameters, target sigma' | **no precedent found** | none |
| rigorous certification of C* (CERT-001) | **no precedent found** | none |

## 4. Conclusion

1. No originality is claimed for Theorem 2. It is presented as a special case of Bioli et al. (2026), with
   a self-contained proof kept because the proof of Theorem 1 uses it. This is already done in rev. 2.2,
   Section 9.
2. Within the literature examined, **no result equivalent to Theorem 1 was identified**. A negative search
   result does not prove that no precedent exists. The combination is global optimality,
   the uniform norm, free inner and outer parameters, a Euclidean bound on the whole parameter vector, the
   exact target sigma', and an exact, certified asymptotic constant. The closest result, Fernández (2026),
   differs in the norm (Hilbert), the model (translates, no inner weight), the constraint (outer weights
   only), and the quantity (excess energy for targets off the boundary).
   The difference in the constraint is formal rather than essential. By Theorem 2 the inner parameters and
   c_0 stay bounded along approximating sequences, so ||theta_k||_2^2 = c_{1,k}^2 + c_{2,k}^2 + O(1); the
   proof's lower bound uses only c_1^2 + c_2^2. The two budgets are asymptotically equivalent on these
   sequences.
3. The possible contribution of CON-001 is therefore Theorem 1 with C* and its certificate. The essential
   distinctions are the freedom of the inner weights and the global characterization of the optimal
   constant. The term alpha x sigma'', which comes from the variation of the common inner weight, is the
   feature absent from all precedents. It shows how the geometry of the parametrization enters the optimal
   constant.

## 5. Limitations of the search

- MathSciNet was not consulted, because of subscription limitations. zbMATH Open gives substantial
  complementary coverage, but the impact of this omission cannot be fully assessed.
- zbMATH was searched through three subject queries only (with year splits, because the pasted pages showed
  only the first 4 results). Google Scholar's "Cited by" was not used. Semantic Scholar, OpenAlex, IEEE Xplore
  and Scopus were used instead.
- Literature in Russian, Chinese and Ukrainian was screened by title and abstract only.
- Recent preprints appear quickly; bioli2026 and fernandez2026 are weeks old. **Repeat the forward-citation
  check of bioli2026, fernandez2026 and zuazua2026 before submission.**
- Residual low-priority items: checked as far as abstracts were retrievable (Section 7).

## 6. Decision

- Scientific conclusion of A2: **approved** (AI-assisted external review, 2026-12-21).
- Formal closure: **approved** (AI-assisted external review, second round, 2026-12-21), after A2-REV-001
  to 004 and the residual checks (Section 7).
- Status line on p. 1 of the proof: changed to "The systematic anteriority search (A2) has been completed
  within its documented scope and limitations." Section 9 now says the search has been completed
  within its documented scope; A2 has been removed from "Open before E4" and replaced by a "Before
  submission" note (update the forward citations of bioli2026, fernandez2026 and zuazua2026).
- No change to the proofs. Evidence level E4 is still pending the researcher's verification of the proof,
  independently of A2.

## 7. Revisions and residual checks (2026-12-21)

- A2-REV-001: the originality wording in Section 4 now says "no result equivalent ... was identified".
- A2-REV-002: the MathSciNet limitation is reworded; its impact is not quantified.
- A2-REV-003: Section 1 now states the interval [-1, 1] and the normalization by symmetries.
- A2-REV-004: the O(R^{-1}) bound (Mahan) and the O(R^{-2}) bound (Zuazua, Fernández) are now in separate
  rows.
- Forward citations of girosi1990 (OpenAlex W2007700211, 912 citing works; log Q15). Screened by three
  title/abstract filters:
  - "best approximation": 31 hits;
  - closure/closed/closedness: 74 hits;
  - sigmoid with derivative, lower bound or rate: 2 hits.
  No precedent for Theorem 1. New titles of interest are all qualitative (existence of best approximation
  or closure, no rates).
- Petersen OpenAlex gap: the cites filter returns 155 works, all retrieved. The counter's 161 includes
  works that the filter does not return.
- Abstracts checked:
  - singh2005: best-approximation results for linear- and sigmoidal-output networks; qualitative.
  - kurkova1995: the best approximation property for one-hidden-layer networks; no rates.
  - kainen1999, kainen2000: no abstract in OpenAlex or Semantic Scholar. Their known content (discontinuity
    of best-approximation maps; existence for Heaviside networks) has no rates. Not re-read.
  - Q11 titles: Matt, Riegler and Voigtlaender (arXiv 2608.30549) is about dimension theory, with no rates
    in a parameter bound. The two SIAM 2026 papers (doi 10.1137/25m1762774 and 10.1137/25m1791470) have no
    retrievable abstract; their titles place them in Tikhonov regularization and PDE energy minimization.
    The blow-up (2022), lossless-compressibility (2023) and singular-learning (2025) titles are about
    training dynamics or reducibility. Assessed from titles only; documented as not fully evaluated.
