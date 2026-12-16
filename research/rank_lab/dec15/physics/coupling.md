# Can a disturbance reach the whole network?

**Tan Rank Lab · Model study · 15 December 2026**  
Albert Tan Sin Hon, project director and publisher. OpenAI Codex developed this numerical comparison. It is an internally checked thought experiment. No device or measurement is claimed.

Imagine 243 real signal amplitudes, labelled 0 to 242. We would like to excite one amplitude and know where the signal can travel. Three proposed coupling patterns have the same rank of 242, yet they give different answers.

## An exact prediction to test first

Use the 17-term pattern below. Set amplitude 36 to one and every other amplitude to zero. Only 36 and 85 move. With time measured in the chosen model units, the exact solution is

    a = sqrt(242/544)
    x[36] = cos(a t)
    x[85] = −sin(a t)

The other 241 amplitudes stay zero. These two coordinates have no links to the rest of the system. This example concerns an isolated pair, distinct from the slowest oscillation of the complete system.

A possible test would implement the equations on a programmable signal processor. Compare a measured trace with these two curves. Predefine a tolerance using instrument noise, initialisation error, numerical discretisation and readout cross-talk. A repeatable response elsewhere above the error budget would challenge the assumed isolation. Adding a known link from 85 to another component would provide a positive control. A digital replay tests implementation fidelity. Establishing a physical model of a material or device would additionally require measured coupling coefficients and independent predictions.

## What the comparison measures

Set dx/dt = Jx. Form J from the five-factor elementary products in [coupling.py](coupling.py). Indices use base-three pair ordinals 01, 02, 12, most significant first. A positive coefficient still produces signed entries within each tile. Each tile contributes 16 disjoint coordinate pairs, and separate tiles have distinct matrix positions. Each of the three real generators is skew-symmetric. Consequently d(xᵀx/2)/dt = xᵀJx = 0. This conserved squared amplitude is the model's energy in normalised coordinates.

For each nominal integer matrix, rank modulo two is 242 by binary elimination. A minor nonzero modulo two is nonzero over the reals. Skew symmetry in odd dimension caps rank at 242. Positive rescaling preserves this rank. Each model therefore has exactly one stationary direction and 121 two-dimensional rotations. The magnitude of each rotation's angular frequency is a positive eigenvalue of iJ. The script checks the nominal frequencies against singular values.

Rescale each generator to a squared Frobenius norm of 242. The sum of the 121 squared angular frequencies is then 121. A reference cycle lasts 2π model time units. No conversion to seconds is assumed. This comparison holds the sum of squared couplings fixed. Material cost, wiring complexity and energy consumption are unmeasured.

| Design | Linked pairs | Separate components | Largest component | Slowest positive frequency | Reference cycles for one slowest turn |
|---|---:|---:|---:|---:|---:|
| 21 terms, index 16 reversed | 336 | 3 | 239 | 0.00378778 | 264.01 |
| 18 positive terms | 288 | 14 | 217 | 0.00051373 | 1,946.55 |
| 17 positive terms | 272 | 8 | 225 | 0.01951106 | 51.25 |

The 17-term example has a slowest turn about 38 times faster than the 18-term example. The 21-term design connects the largest group. A designer limiting the number of coefficients, seeking a fast slowest mode or trying to reach all coordinates faces three different questions. These examples cannot establish a general ordering.

## Sensitivity and limits

Independently multiply each tile coefficient by a uniform pseudorandom factor between 0.99 and 1.01. Rescale the entire matrix as above after each draw. This preserves skew symmetry and the pattern of links. The 16 pairs within each tile change together. The rescaling couples the final amplitudes, so the 1% range applies before rescaling. Use 256 draws per design, in listed term order, with Python random.Random seeded by 20261215 plus the tile count.

| Design | Smallest observed gap | Median gap | Largest observed gap |
|---|---:|---:|---:|
| 21 | 0.00330284 | 0.00381316 | 0.00434078 |
| 18 | 0.0000111852 | 0.000509685 | 0.00107967 |
| 17 | 0.01857729 | 0.01951235 | 0.02049206 |

The gap is the smallest positive angular frequency. A pair below 0.01 completes less than a turn in 100 reference cycles. The 21- and 18-term nominal patterns each have one such pair. The 17-term pattern has none. No extra pair reached the numerical zero tolerance of 10⁻¹⁰ in the 768 sampled runs. Rare outcomes and worst cases remain untested. These runs omit damping, forcing, stray links, delays and noise. Connectivity permits paths but does not guarantee controllability from one input.

**Reproduce.** Run `python3 coupling.py` with Python 3.10 or later and NumPy. Compare with [coupling.json](coupling.json). Tested with Python 3.12.16 and NumPy 2.3.5. Integer and graph counts should agree exactly. Allow floating-point variation in the final reported digits. The numerical comparison relies only on the three specified designs, regardless of the eventual proof status of any minimum.
