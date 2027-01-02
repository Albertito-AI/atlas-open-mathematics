# Research record · ATLAS-NULL-CROSS-01-A4

The starting point is version 3.0 at commit e4e49c4fbb49c0346aab6368f17cf1132aecc4d7 of the research/null-cross-energy branch. The earlier texts remain unchanged. This note records what a critical reader should try to disprove.

## The eight strongest tests

| Challenge | Where the proof must answer it | Residual limitation |
| --- | --- | --- |
| The original numerical record is already impossible. | Proposition 1, p. 3. The earlier outward radius would have to exceed 10. The new experiment changes the values openly. | The paper recovers ambiguity about trapping, not a flat neighbourhood versus trapped matter for the original record. |
| The paired radii might agree only to Taylor order. | Lemma 5 and pp. 18–19. The four rescaled observations are invertible at fixed h. The exact target belongs to the image by a continuous self-map of a closed ball. | No numerical value for the size of that ball or the spacing threshold. No continuous selection of the solutions is needed. |
| The density or velocity derivatives may diverge as the observations approach. | Fixed supports on p. 9, the common energy bound on pp. 11–13 and the comoving estimates on p. 16. The leading proper derivative adjustment is finite on p. 19. | Absolute bounds in the fluid frame. The passage to arbitrary physical caps changes the length scale and infall rate. |
| The apparent success might be an initial-data calculation with no regular history. | Verify the sign of the damping in (20), its unit weight in the symmetriser, the periodic buffer, homogeneous centre and expansion estimates. | A special rapidly moving family. No result on evolution from rest, generic stability or the development after the stated future interval. |
| Infinite coordinate time may conceal incomplete geodesics. | Pages 14–15. Check the sign and partial derivative of the Schwarzschild time transformation. Integrate a single continuous observer energy across repeated crossings of the join. | The constants in the exterior depend on fixed b. Only past causal geodesic completeness is claimed. |
| The boundary might be artificially flat, or the extension might secretly add negative density. | Theorem 6, pp. 21–25. Only the inside of the signed calculation supplies matter. Outside, the mass is constant, density and pressure vanish and the lapse is freely prescribed. The source difference is fourth order. | The surface construction uses analytic data in a collar, with a metric at least C³ across the interface. It does not solve the general rough free-boundary problem. |
| The untrapped crossing might lie on an already trapped slice. | Page 20. The unique maximum moves by order h² and gains only order h⁴ in height. At fixed radius the derivative of compactness with respect to past time is non-positive. | First round marginality on the specified foliation. Event horizons or non-round trapped surfaces are outside the conclusion. |
| The lower error bound might be a property of arbitrary functions rather than of fluids. | Pages 5 and 26. Both lower bounds use members of the fluid family. One uses exact matching and one uses continuous variation of the inner mass on a short smooth slab. | Equal affine spacings and bounded errors in radii, with the meeting radius and calibration exact. No statistical inference model. |

## What to challenge next

The most consequential remaining scientific checks are independent derivation of the uniform energy estimate, a specialist reading of the shrinking analytic disc argument and the moving interface, and independent reconstruction of the inverse map. A physical vacuum means that squared sound speed has a simple zero on each slice. It gives no uniform lower bound on the surface derivative across the entire remote past. For a different pressure law, Corollary 7 states the open condition one would need to check on the data. It cannot simply be assumed if preparation at rest is imposed.

## Reproducibility

All 70 named symbolic groups passed on the recorded run. See README.md, the three Python scripts and results.txt. These are exact algebra checks. No integrated pair of global spacetimes is reported. The interactive graphs either evaluate the stated formulas or illustrate a conditional bound. The package does not contain a numerical collapse solver. The checking process is internal, without a human referee, journal decision or priority determination.
