# CON-001: human verification of the proof (E4 step)

Reviewer: Clarimar (researcher). Document under review: docs/proofs/CON-001_proof.tex, rev. 2.2,
mathematical content frozen on 2026-12-21. Each step was presented in the session with its checkpoints
(prepared with AI assistance); the approvals below were given directly by the researcher, point by point.

| step | date | checkpoints approved | result |
|---|---|---|---|
| Lemma 3 (independence; q not in V; m* > 0; gamma > 0) | 2026-12-31 | (1) Laurent expansions of sigma, sigma', sigma'', sigma''' at i pi, signs and factors 2 and 6; (2) successive elimination: order-3 pole gives E = F = 0, then order 2 gives C = D = 0, then the simple pole gives B = 0, so A = 0; (3) real coefficients make E + F i pi = 0 imply E = F = 0 (likewise C, D); (4) q has a pole of order 4, elements of V at most order 3, so q is not in V; (5) V is finite-dimensional, hence closed, so m* > 0; gamma > 0 by injectivity of T, continuity and compactness of the unit sphere | approved |
| Lemma 4 (even reduction) | 2026-12-31 | (1) P f = (f(x)+f(-x))/2 does not increase the sup norm on the symmetric interval [-1,1] (triangle inequality); (2) even parts of 1, sigma, sigma', x sigma', sigma'', x sigma'' are 1, 1/2, sigma', 0, 0, x sigma'' (sigma(x)+sigma(-x) = 1; parity of the derivatives); (3) q is even, Pq = q; (4) P gives dist(q,V) >= dist(q,W), and W in V gives the reverse, so the distances are equal; (5) the minimum exists (W finite-dimensional; a minimizing sequence is bounded, has a convergent subsequence, and the norm is continuous). Also approved: the reduction applies to the linear space V only, not to the class of two-neuron networks | approved |
| Proposition 5 (upper bound) | 2027-01-02 | (1) with the parameter order (c0,c1,w1,b1,c2,w2,b2), theta_n gives the centred difference beta h^2 + c[sigma(wx+h) - sigma(wx-h)]; (2) Taylor to degree 4 with order-5 remainder, even terms cancel, abs(r) <= M5 h^5/60; (3) the five terms of K, using abs(x) <= 1, h <= 1 and the global bounds M2..M5; (4) norm^2 <= n^2/2 + c' with c' = 4 + delta^+ + delta^2/2 + 4 abs(alpha) + 2 alpha^2 + beta^2 (delta^+ covers negative delta); (5) n^2 = 2(R^2 - c') gives n >= 1 and norm <= R for R^2 >= c' + 1/2, and the limsup follows; (6) the minimum over (alpha,delta,beta) by Lemma 4 gives C* = m*/2. Also approved: only the finiteness of M2..M5 is used | approved |
| Lemma 6 (spectral escape) | 2027-01-02 | (1) (d - tau) = -tau(1 - d/tau); the scalar factors are nonzero for large k, so the renormalized operator annihilates u_k; (2) its coefficients converge to those of L_*, and the loss of order is harmless because the limit is distributional; (3) the pairing converges by uniform convergence of u_k and of the transposed operator applied to psi on supp psi, so L_* u = 0 in D'(I); (4) distributional solutions of a monic constant-coefficient ODE are classical exponential polynomials with entire extension; J_f empty gives u = 0; (5) after a common subsequence every index lies in exactly one of J_f, J_infty. Remark by the reviewer: the statement should say explicitly that J_f and J_infty partition the indices (see proposed wording) | approved |
| Lemma 7 (stable bases) | | | pending |
| Proposition 8 (no divergent inner weights) | | | pending |
| Proposition 9 (rigidity of inner parameters) | | | pending |
| Section 6 (outer coefficients) | | | pending |
| Proposition 11 (local expansion) | | | pending |
| Proposition 12 (global lower bound) | | | pending |
| Corollary 13 (minimal budget) | | | pending |
