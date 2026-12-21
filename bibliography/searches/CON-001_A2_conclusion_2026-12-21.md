# CON-001: conclusion of the systematic anteriority search (A2), draft of 2026-12-21

Status: **draft for the researcher's approval.** This document closes A2 for CON-001 under protocol 01,
table of anteriority levels. A2 is required before declaring novelty or submitting a manuscript. AI review
does not raise evidence levels; approval of this conclusion is the researcher's decision.

## 1. Scope

The claims under test, as stated in docs/proofs/CON-001_proof.tex (rev. 2.2):
- **Theorem 1.** lim_{R->infinity} R^2 E_2(R) = C* > 0, with
  C* = (1/2) min_{alpha,delta,beta} || sigma'''/6 + alpha x sigma'' + delta sigma' + beta ||_inf.
  Here sigma is the logistic function and E_2(R) is the best uniform error for sigma' on the fixed interval
  by two-neuron networks with an offset, all parameters free and a Euclidean bound R on the parameter vector.
- **Theorem 2.** Rigidity of every approximating sequence: w_i -> 1, b_i -> 0, ||theta|| -> infinity,
  a -> 0, c_0 -> 0, omega/h -> 0, 2ch -> 1.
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
| O(R^{-2}) upper bound by a centred difference | **known (particular families)** | zuazua2026 (eq. (21), Gaussians, H^1); fernandez2026 (Ex. 2.1); mahan2021 (O(1/R), forward difference) |
| sharp R^{-2} law with a K'''/6 constant | **close precedent, not equivalent** | fernandez2026, Thm 3.3 and Remark 3.4: excess energy, translated kernels in H^m(R), bound on the outer weights only |
| **Theorem 1**: global lower bound and exact constant C* for the uniform error, free inner parameters, Euclidean bound on all parameters, target sigma' | **no precedent found** | none |
| rigorous certification of C* (CERT-001) | **no precedent found** | none |

## 4. Conclusion (proposed)

1. No originality is claimed for Theorem 2. It is presented as a special case of Bioli et al. (2026), with
   a self-contained proof kept because the proof of Theorem 1 uses it. This is already done in rev. 2.2,
   Section 9.
2. Within the literature examined, **Theorem 1 has no precedent**. The combination is global optimality,
   the uniform norm, free inner and outer parameters, a Euclidean bound on the whole parameter vector, the
   exact target sigma', and an exact, certified asymptotic constant. The closest result, Fernández (2026),
   differs in the norm (Hilbert), the model (translates, no inner weight), the constraint (outer weights
   only), and the quantity (excess energy for targets off the boundary).
3. The possible contribution of CON-001 is therefore Theorem 1 with C* and its certificate. The term
   alpha x sigma'', which comes from the free inner weight, is the feature absent from all precedents.

## 5. Limitations of the search

- MathSciNet was not consulted (subscription). zbMATH Open covers largely the same literature; the risk is
  judged low.
- zbMATH was searched through three subject queries only (with year splits, because the pasted pages showed
  only the first 4 results). Google Scholar's "Cited by" was not used. Semantic Scholar, OpenAlex, IEEE Xplore
  and Scopus were used instead.
- Literature in Russian, Chinese and Ukrainian was screened by title and abstract only.
- Recent preprints appear quickly; bioli2026 and fernandez2026 are weeks old. **Repeat the forward-citation
  check of bioli2026, fernandez2026 and zuazua2026 before submission.**
- Not read, low priority:
  - singh2005 (J. Interdiscip. Math. 8:287–299), whose abstract would confirm "no rates";
  - kainen1999, kainen2000, kurkova1995;
  - the six "possibly related" titles of Q11.

## 6. Decision requested from the researcher

- Approve this conclusion, or mark further searches as required.
- If approved, the status line on p. 1 of the proof is to change from "is in progress and has not yet been
  completed" to "has been completed (bibliography/searches/CON-001_A2_conclusion_2026-12-21.md)". Section 9
  needs no change.
- Evidence level E4 still requires the researcher's verification of the proof, independently of A2.
