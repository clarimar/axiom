# LIT-P02-002: Girosi and Poggio on the best approximation property

Status: 2026-12-18.

- **Read:** MIT AI Memo 1164 (October 1989, 22 p.), "Networks and the Best Approximation Property",
  https://dspace.mit.edu/handle/1721.1/6017. Read through a summarizing fetch tool; the formula of the
  approximating sequence was garbled in the extraction. Confirm against the PDF and against the journal version,
  Biol. Cybern. 63(3), 169-176 (1990), doi:10.1007/BF00195855, which was not seen.
- **Also received (wrong paper, same authors and year):** Poggio and Girosi, "Networks for Approximation and
  Learning", Proc. IEEE 78(9), 1481-1497 (1990). It only states the result and cites the memo/journal paper:
  p. 1487 (item 2) and p. 1493 ("Multilayer networks with sigmoid units do not have, however, the best
  approximation property that regularization networks have [50]"). No proof there. PDF kept in Dropbox
  /axiom/literatura.

## What the memo contains

| Question | Answer |
|---|---|
| Statement | Prop. 4.1 (Sec. 4.1): Sigma_m is not an existence set for m >= 2, via Prop. 3.1 (every existence set is closed). |
| Class | Sigma_m = { sum_{i=1}^m c_i sigma(w_i . x + theta_i) }, one hidden layer, **no constant term c0**; worked with the logistic sigmoid. |
| Witness | **sigma'(w . x + theta) = 1 / (2(1 + cosh(w . x + theta)))**, reached as the limit of a scaled difference of two shifted sigmoids (a difference quotient with shift of order epsilon) in Sigma_2. |
| Why the witness is not in the class | Not proved: "it is easily seen" that g is not in Sigma_m for all m >= 2. |
| Parameter divergence | Not discussed. |
| Rates | None. |
| Space | C[U], U subset of R^d, "unspecified norm"; the non-existence is said not to depend on the norm. |
| Generality claim | The authors say the result holds for "every other non trivial choice of nonlinear function" and deeper networks. Stated without proof and **false in general**: Petersen et al. (Thm 3.8) prove two-layer PReLU networks are closed in C, and note (p. 6) that Kainen et al. (2000) and their Thm 3.8 disprove this conjecture. |

## Consequences for AXIOM

1. **CTRL-004's witness sigma' and its difference-quotient construction are classical** (Girosi-Poggio 1989/1990,
   Prop. 4.1). CTRL-004 is a control of a known result, now with its proper source.
2. **What CTRL-004 adds:** a proof of the step the memo leaves as "easily seen": sigma' is not in N_N for any
   finite N, **including a constant term**, by pole orders at i pi; and the divergence ||theta_n|| -> infinity of
   every minimizing sequence. Both are short and probably folklore; no novelty is claimed.
3. **N4 (Lemma A) and N5 (CON-001) are in neither paper.** Still only two references; the systematic
   anteriority search (A2) remains required. Natural next sources: Kainen-Kurkova-Vogt (1999, 2000) and the
   literature citing Girosi-Poggio 1990 and Petersen et al. 2021.
