# LIT-P02-003: Braess, Nonlinear Approximation Theory (1986)

Status: 2026-12-18. Springer Series in Computational Mathematics 7, doi:10.1007/978-3-642-61609-9 (checked on the
title page). Read: table of contents, Chapter VI Sections 1-2, Chapter VII Sections 1 and 3 (opening), from the
text layer of the PDF; page numbers are the book's printed numbers. PDF kept in Dropbox /axiom/literatura.

## What the book contains, for our questions

| Topic | Location | Content |
|---|---|---|
| Closure of exponential sums | VI.1, pp. 168-169 | Proper sums sum alpha_v e^{t_v x} (E_n^0) are not existence sets for n >= 2; x e^x is a limit (merging of two characteristic numbers). The closure is the set E_n of *extended* exponential sums sum p_v(x) e^{t_v x}, sum (1 + deg p_v) <= n. |
| Existence | VI.2, pp. 170-171 | E_n is an existence set in C (first rigorous proof Werner 1969; simplified by E. Schmidt 1970a, followed in the book; also Kammler 1973a). Key tool, Thm 2.2 (Schmidt): ||u'||_{[a+d, b-d]} <= (c/d) ||u||_{[a,b]} for every u in E_n, c depending only on n (an interior derivative bound giving compactness). A sequence with t -> infinity converges pointwise to a step, but not uniformly. |
| gamma-polynomials | VII.1A, pp. 181-182 | u(x) = sum alpha_v gamma(t_v, x), **t_v in T, a subset of R (one scalar parameter per term)**, X an interval (Hobby-Rice 1967). Kernels discussed: e^{tx}, cosh tx, x^t, (1 - tx)^{-1}, arctan tx, log(1 + tx), sin tx (VII.1E, pp. 189-190). |
| Extended gamma-polynomials | VII.1A, p. 182, (1.4); Def. 1.3, pp. 182-183 | Adjoin t-derivatives gamma^{(mu)}(t_v, x); order = sum (m_v + 1). Hobby and Rice already noted the closure must be taken. The theory requires (extended) sign-regularity / total positivity of the kernel (Karlin 1968), VII.1B. |
| Closure is not always the extended family | VII.1E, pp. 189-190, Ex. 1.15, 1.16, 1.20 | For arctan tx and log(1 + tx) the extended families are **not** existence sets; for the log kernel the closure is larger (Ex. 1.20, Schmidt 1979). Limits with t at the boundary of T add functions beyond parameter derivatives. |
| Rates | VI.3B, p. 177 | Speed of approximation of completely monotone functions as n grows; no rates in terms of a parameter budget at fixed n. |

## Consequences for AXIOM

1. **Lemma A is the two-parameter, sigmoidal analogue of the classical closure theorem for exponential sums**
   (E_n^0 closure = E_n, plus existence). The book's theory covers kernels with **one scalar parameter** and
   sign-regular structure; our neurons sigma(w x + b) carry **two** parameters, and the limit family
   {c0 + a sigma + (1 + kappa x) sigma'} contains the w-derivative x sigma', which a one-parameter theory does not
   produce. With w fixed, sigma(x + b) is a one-parameter kernel; whether it is (extended) sign-regular in b is
   not settled here.
2. **The method transfers, the theorem does not.** The template is VI.2 (Werner, Schmidt): an a priori bound that
   gives compactness, then identification of all limits. For sigmoids an interior derivative bound like Thm 2.2
   fails (a single steep neuron c sigma(w x) is bounded with unbounded derivative), so A.5 (steep neurons) needs a
   different argument; pole location (i pi (2k+1) - b)/w is the natural substitute.
3. **Warning from VII.1E:** "closure = parameter derivatives" fails when parameters run to the boundary of their
   domain (arctan, log kernels). For sigmoids w -> infinity and b -> +-infinity are exactly such boundaries, so
   A.4/A.5 are genuinely needed and cannot be skipped by analogy.
4. **N5 (CON-001):** no parameter-budget rates in the book.
5. **Leads for A2 anteriority:** Werner 1969; Schmidt 1970a; Kammler 1973a,b (existence/characterization for
   exponential sums); Karlin 1968 (total positivity); Hobby-Rice 1967. And the neural-network literature on
   closures of ridge-function sums, still unsearched.
