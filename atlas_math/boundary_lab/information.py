"""Finite experiments for causal order, replica moments and local quantum circuits."""

from cmath import exp as phase
from itertools import product
from math import asinh, comb, cos, fsum, hypot, log2, pi, sqrt
from random import Random


def _mean_rectangle_distance(width, height):
    """Mean geodesic distance of two uniform points on a rectangular flat torus."""
    a, b = width / 2, height / 2
    return hypot(a, b) / 3 + (a**3 * asinh(b / a) + b**3 * asinh(a / b)) / (6 * a * b)


def _diamond_event(rng, periods, duration):
    bound_x, bound_y = min(periods[0], duration), min(periods[1], duration)
    while True:
        t = duration * rng.random()
        x = (rng.random() - 0.5) * bound_x
        y = (rng.random() - 0.5) * bound_y
        if x*x + y*y <= min(t, duration-t)**2:
            return t, x, y


def _precedes(earlier, later, periods, periodic=True):
    dt = later[0] - earlier[0]
    dx, dy = abs(later[1] - earlier[1]), abs(later[2] - earlier[2])
    if periodic:
        dx = min(dx, periods[0] - dx)
        dy = min(dy, periods[1] - dy)
    return dt >= 0 and dx*dx + dy*dy <= dt*dt


def _wilson(successes, count):
    z = 1.959963984540054
    p = successes / count
    denominator = 1 + z*z/count
    centre = (p + z*z/(2*count)) / denominator
    radius = z * sqrt(p*(1-p)/count + z*z/(4*count**2)) / denominator
    return [round(max(0.0, centre-radius), 6), round(min(1.0, centre+radius), 6)]


def _chain_trials(periods, duration, arity, count, seed):
    rng = Random(seed)
    successes = 0
    for _ in range(count):
        events = sorted(_diamond_event(rng, periods, duration) for _ in range(arity))
        successes += all(_precedes(a, b, periods) for a, b in zip(events, events[1:]))
    return {"k": arity, "seed": seed, "chains": successes,
            "frequency": round(successes/count, 6), "wilson_95": _wilson(successes, count)}


def r08():
    """Compare two matched-mean-distance geometries under calibrated sampling."""
    count = 16_384
    durations = (0.4, 1.0, 2.0, 5.0, 16.0)
    geometries = []
    for shape_index, aspect in enumerate((1, 4)):
        mean = _mean_rectangle_distance(1, aspect)
        periods = (1/mean, aspect/mean)
        samples = []
        for index, duration in enumerate(durations):
            seed = 8_100_000 + 1000*shape_index + 10*index
            samples.append({"duration": duration, "counts": [
                _chain_trials(periods, duration, k, count, seed+k) for k in (2, 3)
            ]})
        geometries.append({"aspect": aspect, "periods": [round(x, 9) for x in periods],
                           "samples": samples})
    first, second = (0.8, 0.45, 0.0), (1.0, -0.45, 0.0)
    return {
        "trials_per_cell": count, "total_trials": count*len(durations)*2*2,
        "matched_mean_distance": 1, "flat_probabilities": ["8/35", "4/175"],
        "geometries": geometries,
        "mutation": {"change": "Use Euclidean displacement across the periodic seam",
                     "oracle": True, "control": _precedes(first, second, (1, 1)),
                     "mutant": _precedes(first, second, (1, 1), periodic=False)},
    }


def _partitions(total, slots, upper=None):
    """Positive nonincreasing partitions; omitted coordinates represent zeros."""
    if total == 0:
        yield ()
        return
    upper = min(total, upper if upper is not None else total)
    smallest = (total + slots - 1) // slots
    for first in range(upper, smallest - 1, -1):
        if slots == 1:
            yield (first,)
        else:
            for tail in _partitions(total-first, slots-1, first):
                yield (first, *tail)


def _entropy(weights):
    total = sum(weights)
    return fsum(-(x/total)*log2(x/total) for x in weights if x)


def _power_sums(weights, k):
    return tuple(sum(x**j for x in weights) for j in range(1, k+1))


def _grid_search(total, slots):
    groups = {k: {} for k in (2, 3, 4)}
    number = 0
    for weights in _partitions(total, slots):
        number += 1
        # At fixed total the integer product w**w orders entropies in reverse.
        entropy_key = 1
        for w in weights:
            entropy_key *= w**w
        moments = _power_sums(weights, 4)
        for k, by_moments in groups.items():
            signature = moments[1:k]
            if signature not in by_moments:
                by_moments[signature] = [(entropy_key, weights), (entropy_key, weights), 1]
            else:
                group = by_moments[signature]
                if entropy_key < group[0][0]:
                    group[0] = (entropy_key, weights)
                if entropy_key > group[1][0]:
                    group[1] = (entropy_key, weights)
                group[2] += 1

    cases = []
    for k, by_moments in groups.items():
        best_num = best_den = 1
        best_pair = None
        collisions = 0
        for (small, high_h), (large, low_h), size in by_moments.values():
            if size > 1:
                collisions += 1
            if large*best_den > best_num*small:
                best_num, best_den = large, small
                best_pair = (low_h, high_h)
        case = {"k": k, "collision_classes": collisions, "maximum_gap_bits": 0.0,
                "witness_low_high": None}
        if best_pair is not None:
            low, high = best_pair
            case.update(maximum_gap_bits=round(_entropy(high) - _entropy(low), 10),
                        witness_low_high=[list(low), list(high)])
        cases.append(case)
    return {"denominator": total, "spectra": number, "orders": cases}


def _moment_family(k, binomial):
    if binomial:
        sides = [[], []]
        for r in range(k+2):
            sides[r % 2].extend([r]*comb(k+1, r))
        return sides
    return [[i for i in range(2**(k+1)) if i.bit_count() % 2 == parity] for parity in (0, 1)]


def r09():
    """Exhaust rational grids and check two explicit exact moment-match families."""
    families = []
    for k in range(2, 9):
        for name in ("digit_parity", "binomial"):
            left, right = _moment_family(k, name == "binomial")
            left_moments = _power_sums(left, k+1)
            right_moments = _power_sums(right, k+1)
            if left_moments[:k] != right_moments[:k]:
                raise ArithmeticError("Expected matching integer power sums")
            gap = abs(_entropy(left) - _entropy(right))
            families.append({"k": k, "family": name, "dimension": len(left),
                             "denominator": left_moments[0],
                             "next_numerator_difference": str(left_moments[k] - right_moments[k]),
                             "gap_bits": round(gap, 12), "gap_64_copies_bits": round(64*gap, 10)})
    p, q = (3, 3, 0), (4, 1, 1)
    return {
        "grid_dimension": 8, "grids": [_grid_search(s, 8) for s in (12, 24, 36, 48)],
        "tensor_copies": 64, "families": families,
        "mutation": {"change": "Certify three moments after checking only two",
                     "oracle": False, "control": _power_sums(p, 3) == _power_sums(q, 3),
                     "mutant": _power_sums(p, 2) == _power_sums(q, 2)},
    }


def _terms(n, mask):
    fields = tuple((mask >> j) & 1 for j in range(n))
    return fields, tuple(x ^ y for x, y in zip(fields, fields[1:]))


def _amplitude(fields, bonds):
    """Transfer along an open chain for uniform spins and a diagonal phase."""
    terms = sum(fields) + sum(bonds)
    theta = pi/(2*terms)
    factors = {k: phase(1j*theta*k) for k in range(-2, 3)}
    minus, plus = factors[-fields[0]]/2, factors[fields[0]]/2
    for field, bond in zip(fields[1:], bonds):
        minus, plus = (
            (minus*factors[-field+bond] + plus*factors[-field-bond])/2,
            (minus*factors[field-bond] + plus*factors[field+bond])/2,
        )
    return minus + plus


def _energy(spins, fields, bonds):
    return (sum(x*w for x, w in zip(spins, fields))
            + sum(x*y*w for x, y, w in zip(spins, spins[1:], bonds)))


def _enumerated_amplitude(fields, bonds):
    theta = pi / (2*(sum(fields) + sum(bonds)))
    energies = [_energy(s, fields, bonds) for s in product((-1, 1), repeat=len(fields))]
    return sum(phase(1j*theta*h) for h in energies) / len(energies)


def _defect(fields, bonds):
    return 1 - abs(_amplitude(fields, bonds))**2


def r10():
    """Run depth-two circuits with a certified orthogonal-output input."""
    catalogue = []
    for n in range(3, 11):
        defects = []
        for mask in range(1, 2**n):
            fields, bonds = _terms(n, mask)
            defects.append((round(_defect(fields, bonds), 12), mask))
        best, best_mask = min(defects)
        worst, _ = max(defects)
        catalogue.append({"qubits": n, "masks": len(defects),
                          "minimum_defect": round(best, 10), "maximum_defect": round(worst, 10),
                          "one_minimiser": format(best_mask, f"0{n}b")})
    trajectories = []
    for n in (3, 4, 8, 16, 32, 64, 128, 256):
        mask = sum(1 << j for j in range(0, n, 2))
        fields, bonds = _terms(n, mask)
        terms = sum(fields) + sum(bonds)
        energies = [_energy((1,)*n, fields, bonds),
                    _energy(tuple(1-2*bit for bit in fields), fields, bonds)]
        if energies != [terms, -terms]:
            raise ArithmeticError("The two endpoint phases must be opposite")
        value = _defect(fields, bonds)
        trajectories.append({"qubits": n, "terms": terms, "witness_energies": energies,
                             "alternating_defect": round(value, 10),
                             "one_site_defect": round(1-cos(pi/(2*n))**(2*n), 10),
                             "bond_only_defect": round(1-cos(pi/(2*(n-1)))**(2*(n-1)), 10),
                             "variance_upper_bound": round(pi*pi/(4*terms), 10)})
    fields, bonds = _terms(3, 0b101)
    # Separate gate averages discard the shared middle spin.
    theta = pi/8
    single_edge_trace = sum(phase(1j*theta*(x+x*y)) for x, y in product((-1, 1), repeat=2))/4
    return {
        "catalogue": catalogue, "trajectories": trajectories,
        "total_masks": sum(case["masks"] for case in catalogue),
        "mutation": {"change": "Multiply marginal gate traces despite a shared middle spin",
                     "oracle": 0.5625, "control": round(abs(_amplitude(fields, bonds))**2, 10),
                     "mutant": round(abs(single_edge_trace**2)**2, 10)},
    }
