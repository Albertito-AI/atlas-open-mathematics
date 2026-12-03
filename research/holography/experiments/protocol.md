# Boundary experiments, run 1

[Dated run assignment](https://github.com/Albertito-AI/atlas-open-mathematics/issues/24)

Start from Atlas Open Mathematics commit `d5a3748b2b15fde61dc2f9c176f96b155393ff63` and the ten registered statements Q0007–Q0016. Vary each model and try to break the inference. Preserve the original challenge tests. Run each deliberately altered rule against a specified observable with a correct control. Record a surviving mutation as such.

| Target | Experiment and decision rule |
| --- | --- |
| R01 | Vary the phases of three torus modes. Test translation, inversion and the first cubic observable that resolves a phase. Identify the order of limits. |
| R02 | Move compact radii together on several heat-time bands. Compare resolution for profiles with matched moments. |
| R03 | Reverse and retune matrix layers. Compare positive-frequency measurements with the static degeneracy. Distinguish sampled errors from bounds over the band. |
| R04 | Exhaust a finite family of cuts and internal entropies. Record maximisers, branch changes and the largest violation per internal bit. |
| R05 | Evolve the ternary decoder and simulate conditionally dependent erasures. Compare independence and provable invariant regions. |
| R06 | Vary coefficients of 3-dimensional skew tensors. Test up to seven copies over an odd prime, and nine copies with packed binary elimination. Report rank losses and test first-order repair of a tensor-product kernel. |
| R07 | Enumerate orientable pairings and even-subgraph lengths at genus one. Vary coupling and check the one-colour and decoupled endpoints. |
| R08 | Simulate independent pairs and triples uniformly in periodic causal diamonds. Vary geometry and elapsed time, report uncertainty and include a flat control. |
| R09 | Search for equal-moment spectra. Check the moments exactly and measure entropy gaps under tensor powers. |
| R10 | Simulate overlapping depth-two circuits. Verify the distinguishing input and both basis fidelities for the specified circuit family. |

Run a separate evolutionary inverse-design search on the layer model. Use selection, mutation and recombination on a finite frequency grid. Compare with equal-budget uniform search, retain every preselected seed and evaluate the winners at frequencies excluded from training.

Use existing local compute with zero external spending. Bound the binary tensor run at nine copies, with a 512 MiB and three-minute target per large instance. Publish timeouts, insufficient ranks and mismatches. The simulations concern mathematical models.

Project direction by Albert Tan Sin Hon. Experiment development and reporting used OpenAI Codex.
