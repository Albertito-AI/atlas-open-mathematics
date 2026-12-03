"""Finite experiments for area and entropy, correlated erasures and Wick pairings."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, log, sqrt
from random import Random


EDGES = tuple(combinations(range(4), 2))
SQUARE = ((0, 1), (1, 2), (2, 3), (3, 0))
BOUNDARIES = (1, 2, 4, 7, 3, 5, 6)  # Positive terms first in tripartite information.
GRID = 2**17
SCALE = 2**40


def _entropies(graph):
    """Compute graph-state bipartite entropies as binary cut ranks, in quarter bits."""
    adjacency = [0] * 4
    for edge, (a, b) in enumerate(EDGES):
        if graph & (1 << edge):
            adjacency[a] |= 1 << b
            adjacency[b] |= 1 << a
    result = []
    for side in range(16):
        pivots = {}
        for i, neighbours in enumerate(adjacency):
            if side & (1 << i):
                row = neighbours & (15 ^ side)
                while row:
                    bit = row.bit_length() - 1
                    if bit not in pivots:
                        pivots[bit] = row
                        break
                    row ^= pivots[bit]
        result.append(4 * len(pivots))
    return tuple(result)


def _cut_costs(pins, square):
    """Seven boundary conditions, each with sixteen admissible internal sides."""
    pin_cost = [sum(cap for i, cap in enumerate(pins) if mask & (1 << i))
                for mask in range(16)]
    internal = [sum(3 for j, (a, b) in enumerate(SQUARE)
                    if square & (1 << j) and ((mask >> a) ^ (mask >> b)) & 1)
                for mask in range(16)]
    return [[pin_cost[boundary ^ side] + internal[side] for side in range(16)]
            for boundary in BOUNDARIES]


def r04():
    profiles = defaultdict(list)
    for graph in range(64):
        profiles[_entropies(graph)].append(graph)
    named = {"product": 0, "GHZ_star": 7, "two_Bell_pairs_AC_BD": 18, "cluster_path_ABCD": 41}
    histograms = {name: Counter() for name in named}
    histogram = Counter()
    changed = changed_terms = 0
    strongest = weakest = first_switch = None
    for pins in product((0, 2, 5), repeat=4):
        for square in range(16):
            rows = _cut_costs(pins, square)
            classical = []
            for row in rows:
                minimum = min(row)
                classical.append([i for i, v in enumerate(row) if v == minimum])
            for profile, states in profiles.items():
                scores = []
                switches = 0
                for boundary, row, old in zip(BOUNDARIES, rows, classical):
                    costs = [a + b for a, b in zip(row, profile)]
                    low = min(costs)
                    scores.append(low)
                    if all(costs[i] != low for i in old):
                        switches += 1
                        if first_switch is None:
                            first_switch = {
                                "pins_quarters": list(pins), "square_mask": square,
                                "state_graph_mask": states[0], "boundary_mask": boundary,
                                "classical_internal_masks": old,
                                "corrected_internal_masks": [i for i, cost in enumerate(costs) if cost == low],
                                "best_frozen_cost_quarters": min(costs[i] for i in old),
                                "reoptimised_cost_quarters": low,
                            }
                i3 = sum(scores[:4]) - sum(scores[4:])
                histogram[i3] += len(states)
                changed += len(states) * (switches > 0)
                changed_terms += len(states) * switches
                for name, mask in named.items():
                    if mask in states:
                        histograms[name][i3] += 1
                if strongest is None or i3 > strongest["i3_quarters"]:
                    strongest = {"i3_quarters": i3, "pins_quarters": list(pins),
                                 "square_mask": square, "state_graph_mask": states[0]}
                if weakest is None or i3 < weakest["i3_quarters"]:
                    weakest = {"i3_quarters": i3, "pins_quarters": list(pins),
                               "square_mask": square, "state_graph_mask": states[0]}
    singleton = _cut_costs((2, 2, 2, 2), 0)[0]
    ghz = _entropies(7)
    frozen = singleton.index(min(singleton))
    return {
        "graphs": 1296, "graph_states": 64, "distinct_entropy_profiles": len(profiles),
        "graph_state_pairs": sum(histogram.values()), "bulk_capacity_bits": 4,
        "outcomes_by_i3_quarters": {str(k): histogram[k] for k in sorted(histogram)},
        "signed_ratio_range": [str(Fraction(r["i3_quarters"], 16)) for r in (weakest, strongest)],
        "named_state_histograms": {name: {str(k): h[k] for k in sorted(h)} for name, h in histograms.items()},
        "pairs_with_forced_switch": changed, "boundary_terms_with_forced_switch": changed_terms,
        "first_forced_switch": first_switch, "minimum_example": weakest, "maximum_example": strongest,
        "mutation": {"change": "Freeze the classical cut before adding the GHZ entropy.",
                     "oracle": 2, "control": min(a + b for a, b in zip(singleton, ghz)),
                     "mutant": singleton[frozen] + ghz[frozen]},
    }


def _majority(x):
    return x * x * (3 - 2 * x)


def _evolve(a, b, e, kappa):
    mean = (1 - e) * a + e * b
    return (_majority(kappa * a + (1 - kappa) * mean),
            _majority(kappa * b + (1 - kappa) * mean))


def _rounded_majority(a, b, weight_b, upward):
    """Round f of a convex combination of the scaled coordinates outwards."""
    denominator = 4 * GRID
    numerator = (denominator - weight_b) * a + weight_b * b
    unit = denominator * SCALE
    top = SCALE * numerator**2 * (3 * unit - 2 * numerator)
    bottom = unit**3
    return (top + (bottom - 1 if upward else 0)) // bottom


def _uniform_bound(a, b, lo, hi, upward):
    # With a <= b the first row's weight on b decreases in kappa, the second increases.
    k0, k1 = (lo, hi) if upward else (hi, lo)
    return (_rounded_majority(a, b, GRID - k0, upward),
            _rounded_majority(a, b, GRID + 3 * k1, upward))


def _classify_interval(lo, hi):
    """A sufficient statement for the whole closed cell, including its endpoints."""
    b = 27 * SCALE // 32
    a = 0
    for step in range(24):
        a, _ = _uniform_bound(a, b, lo, hi, False)
    next_a, next_b = _uniform_bound(a, b, lo, hi, False)
    after_one = _uniform_bound(0, SCALE, lo, hi, False)
    if next_a >= a and next_b >= b and after_one[0] >= a and after_one[1] >= b:
        return "persistence", 1
    state = (0, SCALE)
    for layer in range(1, 4097):
        updated = _uniform_bound(*state, lo, hi, True)
        if 2 * max(updated) < SCALE:
            return "recovery", layer
        if updated == state:
            break
        state = updated
    return "undecided", 0


def _coverage():
    stack = [(0, GRID)]
    cells = []
    longest = {"depth": 0}
    while stack:
        lo, hi = stack.pop()
        status, depth = _classify_interval(lo, hi)
        if status == "undecided" and hi - lo > 1:
            mid = (lo + hi) // 2
            stack.extend(((mid, hi), (lo, mid)))
        else:
            cells.append((lo, hi, status))
            if status == "recovery" and depth > longest["depth"]:
                longest = {"depth": depth, "cell_numerators": [lo, hi]}
    intervals = []
    for lo, hi, status in cells:
        if intervals and intervals[-1]["status"] == status and intervals[-1]["end"] == lo:
            intervals[-1]["end"] = hi
        else:
            intervals.append({"start": lo, "end": hi, "status": status})
    return {"denominator": GRID, "intervals": intervals,
            "leaf_cells_by_status": dict(sorted(Counter(c[2] for c in cells).items())),
            "longest_recovery_certificate": longest, "persistent_lower_bound": "27/128"}


def _tree_trial(rng, e, kappa, depth):
    threshold = ((1 - kappa) * e, kappa + (1 - kappa) * e)

    def decode(bit, layers):
        if layers == 0:
            return bit
        failures = 0
        for _ in range(3):
            child = int(rng.random() < threshold[bit])
            failures += decode(child, layers - 1)
        return int(failures >= 2)

    return decode(int(rng.random() < e), depth)


def r05():
    ks = (0, 0.5, 2/3, 0.80, 0.84, 0.85, 0.851, 0.852, 0.87, 0.90, 1)
    depths = (0, 1, 4, 16, 64, 256, 1024)
    layers = []
    for kappa in ks:
        a, b = 0, 1
        values = []
        for depth in range(depths[-1] + 1):
            if depth in depths:
                values.append(round((3 * a + b) / 4, 12))
            a, b = _evolve(a, b, 0.25, kappa)
        layers.append({"kappa": round(kappa, 12), "p_by_depth": values})
    scan = []
    for e in (0.05, 0.15, 0.25, 0.35, 0.45, 0.5):
        by_kappa = []
        for j in range(51):
            a, b = 0, 1
            for _ in range(256):
                a, b = _evolve(a, b, e, j / 50)
            by_kappa.append(round((1 - e) * a + e * b, 10))
        scan.append({"e": e, "stationary_failure_at_depth_256": by_kappa})
    sample = 8192
    kappas = (0.0, 0.84, 0.87, 1.0)
    half_width = sqrt(log(2 * len(kappas) / 0.01) / (2 * sample))
    experiments = []
    for index, kappa in enumerate(kappas):
        rng = Random(20261203 + index)
        failures = sum(_tree_trial(rng, 0.25, kappa, 4) for _ in range(sample))
        a, b = 0, 1
        for _ in range(4):
            a, b = _evolve(a, b, 0.25, kappa)
        observed = failures / sample
        experiments.append({"kappa": kappa, "seed": 20261203 + index, "failures": failures,
                            "prediction": round((3*a+b)/4, 12), "observed": round(observed, 12),
                            "hoeffding_interval": [round(max(0, observed - half_width), 12),
                                                   round(min(1, observed + half_width), 12)]})
    e = Fraction(1, 4)
    a, b = 0, 1
    for _ in range(2):
        a, b = _evolve(a, b, e, 1)
    return {"proof_e_one_quarter": _coverage(), "evolution_depths": list(depths),
            "evolution_e_one_quarter": layers, "phase_scan_kappa_step": "1/50", "phase_scan": scan,
            "trees_per_kappa": sample, "tree_depth": 4, "simulations": experiments,
            "simultaneous_hoeffding_level": 0.99,
            "mutation": {"change": "Redraw siblings from the unconditional erasure rate.",
                         "oracle": str(e), "control": str((1-e)*a+e*b),
                         "mutant": str(_majority(_majority(e)))}}


def _pairings(k):
    """Stream each perfect matching of 2k labelled polygon sides exactly once."""
    partner = [-1] * (2*k)

    def visit(free):
        if not free:
            yield partner
            return
        first = free & -free
        i = first.bit_length() - 1
        others = free ^ first
        candidates = others
        while candidates:
            second = candidates & -candidates
            j = second.bit_length() - 1
            partner[i], partner[j] = j, i
            yield from visit(others ^ second)
            candidates ^= second

    yield from visit((1 << (2*k)) - 1)


def _vertices(partner):
    """The cycles of gamma*pi label the quotient vertices."""
    width = len(partner)
    label = [-1] * width
    count = 0
    for i in range(width):
        if label[i] == -1:
            j = i
            while label[j] == -1:
                label[j] = count
                j = (partner[j] + 1) % width
            count += 1
    return count, label


def _even_lengths(edges):
    parity = [0]
    for a, b in edges:
        boundary = (1 << a) ^ (1 << b)
        parity += [old ^ boundary for old in parity]
    return [side.bit_count() for side, odd in enumerate(parity) if not odd]


def _evaluate(histogram, u):
    return sum(count * u**length for length, count in enumerate(histogram))



def _genus_one_prediction(k):
    catalan = comb(2*k, k) // (k+1)
    constant = comb(k+1, 3) * catalan // 2
    return [constant] + [(k-1)*length*comb(2*k, k-length)//2 for length in range(1, k+1)]


def r07_holdout():
    """Replay the separately declared k=8 test against every pairing of 16 sides."""
    k = 8
    counts = [0] * (k+1)
    genus_counts = Counter()
    for partner in _pairings(k):
        vertices, label = _vertices(partner)
        genus = (k+1-vertices)//2
        genus_counts[genus] += 1
        if genus == 1:
            edges = [(label[i], label[j]) for i, j in enumerate(partner) if i < j]
            for length in _even_lengths(edges):
                counts[length] += 1
    return {"k": k, "pairings": sum(genus_counts.values()),
            "genus_counts": {str(g): genus_counts[g] for g in sorted(genus_counts)},
            "predicted": _genus_one_prediction(k), "enumerated": counts,
            "matches": _genus_one_prediction(k) == counts}


def r07():
    scan = []
    couplings = tuple(Fraction(i, 4) for i in range(5))
    for k in range(2, 8):
        by_genus = Counter()
        polynomials = defaultdict(lambda: [0] * (k+1))
        triples = Counter()
        for partner in _pairings(k):
            number, label = _vertices(partner)
            genus = (k + 1 - number) // 2
            by_genus[genus] += 1
            if genus == 1 or k <= 5:
                edges = [(label[i], label[j]) for i, j in enumerate(partner) if i < j]
                lengths = _even_lengths(edges)
                coefficients = polynomials[genus]
                for length in lengths:
                    coefficients[length] += 1
                if genus == 1:
                    triples[tuple(sorted(lengths[1:]))] += 1
        polynomial = polynomials[1]
        weights = [str(Fraction(_evaluate(polynomial, u), by_genus[1])) for u in couplings]
        result = {"k": k, "pairings": sum(by_genus.values()),
                  "genus_counts": {str(g): by_genus[g] for g in sorted(by_genus)},
                  "genus_one_length_counts": polynomial,
                  "nonempty_length_triples": {",".join(map(str, key)): v for key, v in sorted(triples.items())},
                  "mean_nonempty_length": str(Fraction(sum(i*c for i, c in enumerate(polynomial)), 3*by_genus[1])),
                  "genus_one_mean_weights": weights,
                  "one_block_N4": str(sum(Fraction(count, 4**(2*g)) for g, count in by_genus.items())),
                  "decoupled_two_blocks_N2": str(sum(Fraction(count, 2**(2*g)) for g, count in by_genus.items()))}
        if k <= 5:
            result["full_moment_N4"] = [
                str(sum(Fraction(_evaluate(poly, u), 4**(2*g)) for g, poly in polynomials.items()))
                for u in couplings]
        scan.append(result)
    loops = [(0, 0), (0, 0)]
    u = Fraction(1, 2)
    stripped = [edge for edge in loops if edge[0] != edge[1]]
    return {"couplings": [str(u) for u in couplings], "orders": scan,
            "post_scan_formula": {
                "agreement_through_k7": all(row["genus_one_length_counts"] == _genus_one_prediction(row["k"])
                                            for row in scan),
                "k8_prediction": _genus_one_prediction(8),
                "holdout_replay_function": "r07_holdout"},
            "mutation": {"change": "Discard quotient self-loops before counting even subgraphs.",
                         "oracle": str((1+u)**2), "control": str(sum(u**d for d in _even_lengths(loops))),
                         "mutant": str(sum(u**d for d in _even_lengths(stripped)))}}
