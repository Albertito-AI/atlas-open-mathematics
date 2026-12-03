"""A seeded search for different interiors with similar exterior responses."""

from fractions import Fraction
from random import Random


REFERENCE = (80, 112, 64, 96)
DEEP_ALTERNATIVE = 144
TRAIN = (Fraction(1, 4), Fraction(1), Fraction(3), Fraction(8))
HOLDOUT = tuple(Fraction(i, 8) for i in range(3, 64) if Fraction(i, 8) not in TRAIN)
SEEDS = (7, 31, 73, 101)
POPULATION = 48
GENERATIONS = 32


def response(ticks, frequency, exact=False):
    values = [Fraction(a, 64) if exact else a / 64 for a in ticks]
    inner = values[-1]
    for first in reversed(values[:-1]):
        inner = first - first*first / (frequency + first + inner)
    return inner


def exact_gap(ticks, grid):
    return max(abs(response(ticks, s, True) - response(REFERENCE, s, True)) for s in grid)


def search(seed, generations=GENERATIONS, population=POPULATION):
    """Both methods see the same initial pool, spend the same number of evaluations."""
    rng = Random(seed)
    uniform_rng = Random(seed)
    train = [float(s) for s in TRAIN]
    target = [response(REFERENCE, s) for s in train]

    def fresh(generator):
        return tuple(generator.randint(32, 160) for _ in range(3))

    def score(genome):
        full = genome + (DEEP_ALTERNATIVE,)
        return max(abs(response(full, s) - k) for s, k in zip(train, target))

    pool = [fresh(rng) for _ in range(population)]
    history = []
    for generation in range(generations):
        ordered = sorted((score(genome), genome) for genome in pool)
        history.append(ordered[0][0])
        if generation + 1 == generations:
            break
        parents = [genome for _, genome in ordered[:max(2, population // 4)]]
        pool = [parents[0]]
        while len(pool) < population:
            if rng.random() < 0.10:
                pool.append(fresh(rng))
                continue
            left, right = rng.choices(parents, k=2)
            child = [rng.choice(pair) for pair in zip(left, right)]
            locus = rng.randrange(3)
            step = rng.choice((-16, -8, -4, -2, -1, 1, 2, 4, 8, 16))
            child[locus] = min(160, max(32, child[locus] + step))
            pool.append(tuple(child))
    winner = ordered[0][1] + (DEEP_ALTERNATIVE,)
    budget = population * generations
    random_winner = min((fresh(uniform_rng) for _ in range(budget)), key=score) + (DEEP_ALTERNATIVE,)

    def summary(ticks):
        return {"ticks": list(ticks), "training_error_exact": str(exact_gap(ticks, TRAIN)),
                "held_out_error_exact": str(exact_gap(ticks, HOLDOUT)),
                "held_out_error": round(float(exact_gap(ticks, HOLDOUT)), 10)}

    return {"seed": seed, "evaluations_per_method": budget, "evolved": summary(winner),
            "uniform": summary(random_winner),
            "best_error_by_generation": [round(x, 10) for x in history]}


def evolution():
    return {"reference_ticks": list(REFERENCE), "denominator": 64,
            "training_frequencies": [str(s) for s in TRAIN], "held_out_count": len(HOLDOUT),
            "population": POPULATION, "generations": GENERATIONS,
            "runs": [search(seed) for seed in SEEDS]}
