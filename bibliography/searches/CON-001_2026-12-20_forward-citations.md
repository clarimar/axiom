# CON-001 — A2 search log: forward citations and keyword searches (2026-12-20)

Section 9 of the proof (rev. 2.2) was approved by external review on 2026-12-20. It is frozen until A2 is
concluded.

Each query below records: database, date, query, hits, selection and exclusion, full-text availability,
related results, and classification. Exclusion criterion E1: applications or settings with no closure,
no limit of fixed-width networks and no parameter–error rate (PDE solvers, statistics, ReLU-specific
expressivity, training dynamics without approximation rates). An empty or low result is recorded too. The
absence of indexed citations does not show that related work does not exist.

## Q1. Works citing Fernández 2026 (arXiv 2610.06770)

- Database / date: Semantic Scholar Graph API, `paper/arXiv:2610.06770/citations`, 2026-12-20.
- Hits: 1.
- Selected: Fernández and Zuazua, "Adaptive Gaussian Approximation of Elliptic Problems", arXiv 2612.04331
  (3 Dec 2026). Abstract read (full text open).
- Content: block grouping of colliding Gaussians; minimizing sequences at fixed scale and budget
  converge (up to a subsequence) to a minimizer; an adaptive descent method. No parameter–error rate, no
  constant, no lower bound, no sigmoid, no uniform norm.
- Classification: not a precedent for Theorem 1. Same group; to watch for later versions.

## Q2. Works citing Bioli et al. 2026 (arXiv 2611.30553)

- Database / date: Semantic Scholar Graph API, 2026-12-20.
- Hits: 1.
- Selected: Grohs and Trödler, "Full Rank and Stable Sampling of tanh Networks", arXiv 2611.25867
  (20 Nov 2026; a citing version must be later). Abstract read.
- Content: identifiability and stable recovery of tanh networks from 2P+1 samples (full rank of the
  differential, regular parameters in the sense of Vlačić–Bölcskei). No rates, no limits, no closure.
- Classification: not a precedent.

## Q3. Works citing Mahan et al. 2021 (doi 10.1016/j.neunet.2021.01.007)

- Database / date: Semantic Scholar Graph API, 2026-12-20 (an earlier query that day failed).
- Hits: 14.
- Already read (LIT-P02-006): 2612.04331, bioli2026, martinet2026, lindsey2026, kassing2026,
  fernandez2026, zuazua2026, le2023.
- Excluded by E1 on title and venue: Poisson–Boltzmann electrostatics (JCP 2025); Brownian-bridge prior
  (arXiv 2503.00213); "Learning zeros of Fokker–Planck operators" (arXiv 2306.07068); "Lunaport"
  (arXiv 2107.14423).
- Excluded by E1 after reading: the WAN discretization papers (SIAM J. Sci. Comput. 2024; arXiv 2307.05012).
  The introduction was read: it gives an upper bound for ReLU in H^1 and only a qualitative remark that
  parameter norms explode outside the class. No lower bounds, no sigmoid analysis.
- Classification: no new precedent.

## Q4. Works citing Petersen, Raslan and Voigtlaender 2021, page 2 (offset 100)

- Database / date: Semantic Scholar Graph API, 2026-12-20.
- Hits: 44 on page 2, so 144 in total. Page 1 was screened in LIT-P02-006.
- Selected and read (abstract and the relevant part of the full text): Lim, Michałek and Qi, "Best k-layer
  neural network approximations", arXiv 1907.01507.
  - Prop. 2: best approximation is not attained for sigmoid and tanh two-layer networks, on a
    positive-measure set of responses. The proof works with the closure of the image of a finite sample
    map, not with derivative limits. No rates, no lower bounds, no constants.
  - Classification: related (non-attainment with free weights); not a precedent for Theorems 1–2.
- Noted, not read (low relevance by title): "Unfavorable structural properties of the set of neural
  networks with fixed architecture" (SampTA 2019) and "The structure of spaces of neural network functions"
  (SPIE 2019), both conference versions of petersen; "How degenerate is the parametrization of neural
  networks with the ReLU activation function?" (arXiv 1905.09803).
- Noted: three Zenodo records from 2026 (10.5281/zenodo.25199142, .25231516, .25239039), ReLU or
  unrelated by title, not peer reviewed.
- Excluded by E1: the other 37 entries (PDE solvers, error analysis of SGD, finance, ResNets, ReLU rates).

## Q5. Keyword searches (web search engine, 2026-12-20)

1. "optimal rate approximation of activation derivative by two neurons bounded weights sharp constant
   sigmoid".
2. "parameter growth" lower bound approximation error fixed width shallow network non-closed boundary
   rate R^{-2}.

- Hits: about 10 each. Found: Siegel–Xu (arXiv 2101.12365, 2106.14997), sharp n-width and entropy rates
  in the number of neurons with bounded weights; Holler–Morina; fernandez2026; ReLU fixed-width rates
  (arXiv 2612.08525, 2611.13952).
- None treats the error of a fixed-width network as a function of the parameter budget for the
  derivative of the activation. Classification: no precedent.

## Q6. Databases not reachable from this session

- zbMATH Open (api.zbmath.org and zbmath.org): client error. arXiv API (export.arxiv.org): robots
  disallowed. MathSciNet: subscription.
- To be run by the researcher (Portal CAPES). Suggested queries:
  - **zbMATH Open:**
    - `ab:(sigmoid* & closure) & py:1985-2026`
    - `cc:41A30 & ab:("neural network*" & ("best approximation" | existence | "non-closed" | nonclosed))`
    - `ab:("parameter growth" | "parameter escape" | "coercivity gap")`
    - `ab:(ridge & sum* & limit* & derivative*)`
    - Citations of williamson1995 and gori1998, through "Cited by" on their zbMATH records.
  - **MathSciNet:**
    - `Anywhere="sigmoid*" AND Anywhere="closure"`, with MSC 41A30 and 68T07.
    - `Anywhere="best approximation" AND Title="neural network*"`, with MSC 41A50.
    - `Anywhere="derivative" AND Anywhere="neuron*" AND Anywhere="rate"`.
    - Forward citations of Williamson–Helmke 1995 and of Gori–Scarselli–Tsoi 1998.

## Q7. zbMATH Open, run by the researcher (2026-12-20, 19:00 BRT)

- Query: the title "Existence and uniqueness results for neural network approximations", entered as free
  text (not the ti: field).
- Hits: 11 documents. All match words only, none is the paper. They are:
  - convertible-bond pricing (JCAM 2027);
  - ATSF 2024 proceedings;
  - Markovian BSDEs (arXiv 2604.24392);
  - WiSDM 2023 proceedings;
  - three papers by K.-S. Chiu on impulsive and delayed network stability (2021–2022);
  - travelling waves via neural networks (J. Sci. Comput. 2021);
  - spiking neurons (J. Math. Biol. 2011);
  - Neural, Parallel and Scientific Computations proceedings (2010);
  - the MTNS '93 proceedings, Vol. II (eds. Helmke, Mennicken, Saurer; Zbl 0797.00031).
- Conclusion: williamson1995 (IEEE TNN 6(1):2–13, doi:10.1109/72.363455) exists; the PDF has been read.
  It does **not appear to be indexed** in zbMATH under its title, so zbMATH cannot give its citations.
- Excluded by E1: all 11. Note: the MTNS '93 proceedings may contain a Helmke–Williamson conference paper
  (a precursor of helmke1993/helmke1995). Low priority; not requested.
- Next: confirm with `ti:` and `au:Williamson & au:Helmke & py:1995`. If there is still no hit, take the
  citations from IEEE Xplore ("Cited by") or Google Scholar.

## Q8. IEEE Xplore "Cited by" for williamson1995, run by the researcher (2026-12-20, 19:02 BRT)

- Hits: 37, of which 7 are IEEE publications and 30 come from other publishers (CrossRef).
- All 37 already appear in the Semantic Scholar list of 54 (LIT-P02-006). No new title.
- Already read: gori1998, gori1996 (conference version; not read separately), pinkus1999, sontag1996,
  li1998, lichow1996, helmke1995.
- Excluded by E1 on title and venue (applications or training methods): Celikoglu (×6, traffic and
  transport), Shaw et al. 2004, Petridis–Kehagias 1998, Lursinsap 1995, Larchie et al. 1995, Lapeyre–Lelong
  2021, Qin 2020, Ramapuram et al. 2020, Tyagi et al. 2019, Li et al. 2015 (flotation), Bellamine (×2),
  Deniz–Celikoglu 2013, Satsangi et al. 2011, Chelgani–Jorjani 2011, Dayhoff 2007, Curry–Morgan 2006,
  Koutroumbas 2003, Popovic 2000, Hou–Pern 2000, Meade–Zeldin 1998, Egmont-Petersen et al. 1998,
  Cavalieri–Mirabella 1997, Lagaris et al. 1997, Blackmore et al. 1997 (MCSS, congregational gradient
  descent), Mandayam et al. 1996.
- Bibliographic data obtained: sontag1996 is Adv. Comput. Math. 5(1):245–, 1996.
- Conclusion: the forward citations of williamson1995 are exhausted across two sources (Semantic Scholar
  and IEEE Xplore). No precedent for CON-001 Theorem 1.

## Q9. Backward references of mahan2021, petersen and gori1998 (2026-12-21)

The researcher sent reference lists. These are **backward** references (works cited by the three papers),
not forward citations; the forward-citation step for these three is still open. The lists were screened
for older work not yet seen:
- mahan2021: the full list.
- petersen: the full list.
- gori1998: refs. [1]–[7] only.

Not yet seen and possibly related (closure, best approximation, discontinuity of best approximation):
- Kainen, Kůrková and Vogt: Approximation by neural networks is not continuous, Neurocomputing 29 (1999)
  47–56; Best approximation by Heaviside perceptron networks, Neural Netw. 13 (2000) 695–697;
  Approximative compactness of linear combinations of characteristic functions, J. Approx. Theory 257
  (2020).
- Kůrková: Approximation of functions by perceptron networks with bounded number of hidden units, Neural
  Netw. 8 (1995) 745–750.
- Maiorov: Best approximation by ridge functions in L_p-spaces, Ukr. Mat. Zh. 62 (2010) 396–408.
- Anselone and Korevaar: Translation invariant subspaces of finite dimension, Proc. AMS 15 (1964) 747–752.
  This is the classical fact that such spaces are spanned by x^k e^{lambda x}, the background of the
  exponential-sum closures.
- Minai and Williams: On the derivatives of the sigmoid, Neural Netw. 6 (1993) 845–853. Formulas for
  sigma^(n); background for C*.
- Hornik, Stinchcombe and White 1990 (derivatives) and Ellacott 1994 (Acta Numerica).

Assessment from titles and known content: none treats the error of fixed-width networks as a function of
a parameter budget. Kainen–Kůrková–Vogt (1999, 2000) and Kůrková (1995) are the only ones worth a quick
check, for any rate statement. Everything else (universal approximation, ReLU rates, deep-learning
applications, textbooks) is excluded by E1.

## Q10. ScienceDirect/Scopus "Cited by" for mahan2021, run by the researcher (2026-12-21)

- Hits: 5 (Scopus), of which 4 were shown:
  - Huang et al., Poisson–Boltzmann electrostatics, JCP 544 (2026);
  - Alberts and Bilionis, Brownian-bridge prior, SIAM/ASA JUQ 14 (2026);
  - Bertoluzza et al., WAN discretization, SIAM J. Sci. Comput. 46 (2024);
  - Le, Riccietti and Gribonval, NeurIPS 36 (2023).
- All four are already in Q3 (Semantic Scholar, 14 hits). Excluded by E1, apart from le2023 (already read).
- Fifth item: not shown in the pasted page. Scopus's count (5) is below Semantic Scholar's (14), since the
  arXiv-only works are not indexed in Scopus.
- Also sent: the full backward reference list of gori1998 ([1]–[14]: Hertz et al., Cybenko, Hornik et al.,
  Funahashi, Hornik 1993, Leshno et al., Ellacott, Barron, Mhaskar–Micchelli, Scarselli–Tsoi 1998,
  williamson1995, Braess 1986, Abramowitz–Stegun, Gantmakher). No new related work. Petersen's backward
  list was sent again; it is unchanged from Q9.
- Conclusion: the forward citations of mahan2021 are exhausted across two sources. Still open: the forward
  citations of gori1998 and petersen.

## Q11. Forward citations of gori1998 and petersen via OpenAlex (2026-12-21)

The researcher's file ref.odt again held **backward** reference lists (gori1998 [1]–[7], mahan2021,
petersen [1]–[73]), with nothing new beyond Q9/Q10. The forward citations were therefore taken from
OpenAlex and Semantic Scholar.

**gori1998** (OpenAlex W2107831562).
- OpenAlex: 4 citing works (5 announced). Semantic Scholar: 4, the same ones.
- The four works:
  - Scarselli et al., Computational capabilities of graph neural networks (IEEE TNN 2009);
  - Neural networks for relational learning (Mach. Learn. 2011);
  - Deep architectures (book chapter, 2018);
  - Recursive networks: an overview of theoretical results (1999).
- All four are about graph or recursive networks by the same group. Excluded by E1.
- IEEE Xplore "Cited by" for gori1998 was not run. Optional.

**petersen** (OpenAlex W2811254153).
- cited_by_count = 161. Retrieved: 88 works from 2024 onwards and 67 up to 2023, so 155. Semantic Scholar
  had 144.
- Not seen before, and possibly related; to check only if time allows:
  - Convergence rates for Tikhonov regularization on compact sets: application to neural networks, SIAM
    2026, doi 10.1137/25m1762774;
  - A convergence framework for energy minimization of linear self-adjoint elliptic PDEs in nonlinear
    approximation spaces, SIAM 2026, doi 10.1137/25m1791470;
  - Maximally spread out measures and implications for phase transitions in approximation theory, arXiv
    2608.30549;
  - Blow up phenomena for gradient descent optimization methods in the training of artificial neural
    networks, 2022;
  - Proximity to losslessly compressible parameters, 2023;
  - A singular perspective on machine learning, 2025.
- ReLU-only, not relevant to sigmoids: Defining equations for two-block shallow ReLU pattern varieties,
  arXiv 2611.23846; Sharp closure thresholds for two-hidden-layer ReLU networks, Zenodo 22728501; On the
  existence of minimizers in shallow residual ReLU networks, SIAM 2024.
- Everything else is already in LIT-P02-006, or excluded by E1: PDE solvers, optimizers (Adam and SGD),
  identifiability of ReLU networks, applications.
- No title suggests a parameter-budget rate for sigma' or for any smooth activation.

**Conclusion of the forward-citation step:** all seven anchor papers are done:
- williamson1995 (Q8);
- mahan2021 (Q3, Q10);
- petersen (Q4, Q11);
- gori1998 (Q11);
- fernandez2026 (Q1);
- bioli2026 (Q2);
- barrar1973 (LIT-P02-006).
No precedent for CON-001 Theorem 1.

## Q12. zbMATH Open subject search 1, run by the researcher (2026-12-21, 10:29 BRT)

- Query: `ab:(sigmoid* & closure)`. The pasted page shows 3 documents; the "Found N" header was not
  included.
- Results:
  - Yahyaoui, Ayadi and Habbal, Fisher-KPP with time dependent diffusion ... wound closure, Math. Biosci. 292
    (2017), Zbl 1378.92020. "Closure" means wound closure. Off topic.
  - Sandberg, Separation conditions and criteria for uniform approximation of input-output maps, Int. J.
    Circuit Theory Appl. 26 (1998), Zbl 0962.93043, MSC 41A30. Density and universal approximation of
    dynamical maps; no fixed width, no rates.
  - Chui and Li, Approximation by ridge functions and neural networks with one hidden layer, J. Approx.
    Theory 70 (1992), Zbl 0768.41018. Density with integer weights; no fixed width, no rates.
- Classification: excluded by E1. No precedent.
- An earlier attempt for query 2 used a website search box, not the zbMATH database, and is not counted.

## Q13. zbMATH Open subject search 2, run by the researcher (2026-12-21, 10:30 BRT)

- Query: `cc:41A30 & ab:("neural network*" & "best approximation")`. "Found 7 Documents"; the pasted page
  shows 4 of them.
- Results shown:
  - Fabiani, Random projection neural networks of best approximation, SIAM J. Math. Data Sci. 7 (2025),
    Zbl 1565.41005. Random inner weights with linear least squares; not fixed width with a parameter budget.
    Excluded.
  - Petrova and Wojtaszczyk, Limitations on approximation by deep and shallow neural networks, JMLR 24
    (2023), Zbl 1579.41021. Lower bounds for model classes (compact sets) in terms of the number of
    parameters, through stability and widths; no fixed-target rate for sigma'. Related in spirit (lower
    bounds); not a precedent.
  - Pinkus, Ridge functions, Cambridge Tracts 205 (2015), Zbl 1331.41001. The monograph includes existence
    of best approximation and closure for sums of ridge functions; no rates in a parameter budget. Background.
  - Ismailov, Approximation by neural networks with weights varying on a finite set of directions, JMAA 389
    (2012), Zbl 1348.41013. Density with restricted directions. Excluded.
- The 3 results not shown are to be sent.

## Q14. zbMATH Open subject search 3, run by the researcher (2026-12-21, 10:30 BRT)

- Query: `ab:("parameter growth" | "parameter escape")`. "Found 12 Documents"; the pasted page shows 4.
- Results shown:
  - Luo et al., varying-parameter ZNN scheme for TVCQP, CNSNS 163 (2026), Zbl 08238378. Off topic.
  - Zhang et al., Lagrangian framework for convex optimization, arXiv 2612.04964. Off topic.
  - Fernández, Singular parameters and missing limits in neural PDE solvers, arXiv 2610.06770. Already read
    (fernandez2026). zbMATH indexes it with MSC 41A30, 41A63, 46E35, 65D12, 68T07.
  - White, block-statistic generating function, arXiv 2609.17561. Off topic.
- The 8 results not shown are to be sent.

## Q13b / Q14b. zbMATH Open, queries split by year (2026-12-21, 10:35 BRT)

The pasted page shows only the first 4 results of a query, so the queries were split by year.

**Q13b.** `cc:41A30 & ab:("neural network*" & "best approximation") & py:1900-2011`: 3 documents. With Q13,
all 7 have now been seen.
- Li, Du, Zhang and Wang, small-world feedforward network and function approximation, Control Theory Appl.
  27 (2010), Zbl 1232.92011 (in Chinese). Excluded.
- Singh and Chandra, Sigmoidal FFANN's and the best approximation property, J. Interdiscip. Math. 8 (2005)
  287–299, Zbl 1172.41307. Existence or non-existence of best approximation for sigmoidal networks, in the
  line of Girosi–Poggio. Related; no rates are expected. Abstract not yet seen (zbMATH is not reachable from
  the session).
- Ge, The best approximation property for three-layer feedforward neural networks, Math. Appl. 12 (1999)
  47–49, Zbl 0933.41013 (in Chinese, 3 pp.). Same theme; no rates expected.

**Q14b.** `ab:("parameter growth" | "parameter escape")`, split by year:
- py:2020-2025: 0 documents.
- py:1900-2019: 6 documents, 4 shown. Coupled oscillators (2013), thermal cavitation (2013), a modified beta
  function (2011), and two-parameter growth of meromorphic functions (2009). All off topic: "parameter
  growth" is used in another sense.
- Seen so far: 8 of 12 (4 from 2026 + 4 up to 2019). Unseen: 2 from 2026 and 2 up to 2019. To close the gap,
  the query was restricted to MSC 41 and 68T (Q14c).

## Q14c. zbMATH Open, query 3 restricted to MSC 41 and 68T (2026-12-21, 10:36 BRT)

- Query: `ab:("parameter growth" | "parameter escape") & (cc:41* | cc:68T*)`.
- Hits: 2, both already seen: Luo et al. (ZNN, off topic) and fernandez2026 (read).
- Conclusion: the 4 unseen results of Q14 lie outside approximation theory and machine learning. Q14 is closed.

## Q15. Forward citations of girosi1990 via OpenAlex (2026-12-21)

- girosi1990 is OpenAlex W2007700211, with 912 citing works. Screened with title/abstract filters inside
  the cites set:
  - "best approximation": 31 hits. Already known: williamson1995, kurkova1995, kainen2000, fernandez2026,
    kassing2026, le2023, fabiani2025. Gaussian/RBF best-approximation papers (1994–2008) concern RBF error
    bounds. Kainen–Kůrková–Vogt 2003 (half-spaces, JAT) and Kůrková et al. 2013 (book chapter) are
    qualitative. The rest are applications.
  - closure / closed / closedness: 74 hits. Mostly adaptive control ("closed-loop"). Relevant ones are
    already known: petersen, mahan2021, martinet2026, dereich2023, le2023. Also "Polynomial functions can be
    realized by finite size multilayer feedforward neural networks" (1991; qualitative) and "Approximation of
    function and its derivatives using radial basis function networks" (2003; RBF).
  - sigmoid with derivative, lower bound or rate: 2 hits, both off topic.
- Conclusion: no precedent for Theorem 1.
- Petersen gap: `filter=cites:W2811254153` returns meta.count 155, all of which were retrieved in Q11.

## State of A2 after this log

- Theorem 2: fully anticipated (bioli2026).
- Theorem 1 (global lower bound, rate R^{-2}, exact constant C* in the uniform norm with free inner
  parameters and a Euclidean bound on all parameters): no precedent found in Q1–Q5. Closest:
  fernandez2026 (excess energy, translated kernels, H^m).
- Done: williamson1995 forward citations (Q8).
- Done: mahan2021 forward citations (Q3 + Q10).
- Done: forward citations of gori1998 and petersen (Q11). The forward-citation step is complete.
- Done: zbMATH subject searches (Q12–Q14c). MathSciNet not consulted.
- Conclusion: CON-001_A2_conclusion_2026-12-21.md, approved by AI-assisted external review on 2026-12-21 (two rounds), with
  revisions and residual checks applied. A2 closed within its documented scope.
