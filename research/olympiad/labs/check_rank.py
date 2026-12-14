"""Exhaust the badge puzzle directly. Python 3.10 or later, standard library."""

from itertools import combinations, product


def matches(a, b):
    return sum(i == j for i, j in zip(a, b, strict=True))


def team_ok(team):
    return all(matches(a, b) == 0 for a, b in combinations(team, 2))


def opponents_ok(one, two):
    return set(one).isdisjoint(two) and all(
        matches(a, b) >= 1 for a, b in product(one, two)
    )


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


def cyclic(q):
    return [
        [tuple((i + j * t) % q for j in range(q)) for i in range(q)]
        for t in range(q)
    ]


def verify():
    badges = list(product(range(3), repeat=3))
    teams = [t for t in combinations(badges, 3) if team_ok(t)]
    check(len(teams) == 36, "first teams")
    rosters = set()
    for first in teams:
        others = [t for t in teams if opponents_ok(first, t)]
        check(len(others) == 2, "exactly two possible opponents")
        check(opponents_ok(*others), "opponents coexist")
        roster = tuple(sorted([first, *others]))
        rosters.add(roster)
        for team1, team2 in combinations(roster, 2):
            check(all(matches(a, b) == 1 for a, b in product(team1, team2)),
                  "cross-team agreement count")
    check(len(rosters) == 12, "unordered rosters")
    for q in (2, 3, 5, 7, 11, 13):
        roster = cyclic(q)
        check(all(team_ok(team) for team in roster), "within-team check")
        for left, right in combinations(roster, 2):
            check(opponents_ok(left, right), "opponent check")
        check(len({w[:2] for t in roster for w in t}) == q*q, "distinct prefixes")
    four = cyclic(4)
    check(matches(four[0][0], four[2][1]) == 0, "composite counterexample")
    print("2,925 triples checked. 36 teams, each with two compatible opponents. "
          "12 maximum rosters. Six prime sizes and a failure at size four checked.")


if __name__ == "__main__":
    verify()
