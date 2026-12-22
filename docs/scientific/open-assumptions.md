# Unresolved scientific assumptions

Work order section 39 requires these to be identified before features are built. Each one needs a
decision, ideally from a specialist, before the listed task can be accepted. The recommendations are
engineering proposals, not established results.

| # | Question | Why it matters | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| A1 | Which sign conventions are canonical? | Mixed conventions flip the sign of curvature and energy | Signature (-,+,+,+), Riemann and Einstein signs as in Misner, Thorne and Wheeler, G = c = 1; convert at the boundaries | P2-A1.2 |
| A2 | What does "total energy" mean? | General relativity has no unique local gravitational energy. The integral of Eulerian energy density, ADM mass and Komar mass differ | Store the named measure with every value and refuse to compare different measures | P2-B1.1, P3-B1.2 |
| A3 | Which observers define an energy-condition violation? | A sample of observers can prove a violation but never its absence | One violating observer gives FAIL. A sampled pass gives INCONCLUSIVE. PASS requires an algebraic argument, such as the Hawking-Ellis type of T | P2-B1.1 |
| A4 | Do quantum inequalities apply? | The common flat-space inequalities assume free fields and sampling times short compared with the curvature radius | Evaluate only where the assumptions are recorded, otherwise report NOT_APPLICABLE | P2-B1.1 |
| A5 | What counts as stable? | Linear mode stability, nonlinear stability and semiclassical stability are different claims | Name the notion in every claim. RL results never count as evidence | P3-C1.1, P3-C1.3 |
| A6 | Which published results are the reference for "positive-energy" warp drives? | Some published claims are disputed, and often concern only selected observers | Encode the disputed papers as SUPPORTS and CONTRADICTS links and test the claims for all observers | P2-C1.3 |
| A7 | How are causality claims limited? | Horizons and closed timelike curves are global properties | Report local results as local and never infer global causality from them | P2-B1.1 |
| A8 | How are candidates normalised for comparison? | Energy scales strongly with velocity, radius and wall thickness, so it is easy to "improve" by changing them | Compare only at fixed velocity, radius and wall-thickness definition | P3-B1.2 |
| A9 | What makes two metrics different? | The same geometry can appear in different coordinates, which would create false novelty | Compare curvature invariants. Matching invariants suggest equivalence but do not prove it | P3-B1.1 |
| A10 | Can two engines built on SymPy verify each other? | Section 21.1 requires independent implementations, and EinsteinPy also uses SymPy | Treat EinsteinPy as a cross-check and the numerical engine as the independent method | P2-A1.3 |
