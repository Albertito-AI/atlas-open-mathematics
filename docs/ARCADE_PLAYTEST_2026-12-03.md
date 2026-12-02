# Olympiad playtest, 3 December 2026 (Singapore)

Following [Wednesday’s Target Forge review](ARCADE_PLAYTEST_2026-12-02.md), this desktop Chrome maintainer check returned to the Olympiad after Sunday's shifted-squares trial. Recent relevant commits, issues and pull requests in the mathematics and profile repositories were checked. No external report about this trial appeared in the sampled issues.

From [Albert’s homepage](https://alberttansinhon.com/) I pressed Enter on **Play the math arcade**, chose **Enter the Olympiad** and opened [The Last Counter](https://alberttansinhon.com/math-arcade/olympiad/#last-counter). I opened the first hint, the ticket application, its worked model, the proof and the numerical checkpoints. Submitting **7** for the maximum number of trades from eight counters produced the correct feedback: four trades at A, two at B and one at C leave one counter. The feedback gave a way both to attain seven and to rule out eight.

## Why an extra ticket can change the answer

The illustrative club example asks for an exact final inventory. Red, blue and gold have weights 1, 2 and 4. Exchanging two tickets for one of the next colour preserves weight modulo seven. Starting with eight red, three red exchanges and one blue exchange leave exactly two red, one blue and one gold (weight eight). Two red and two blue weigh six and cannot be the final inventory. From nine red, neither exact bundle is possible because neither weight is congruent to nine modulo seven. If a visitor may set aside one spare red ticket, the first bundle can still be assembled alongside it. That distinction is why it matters whether spare tickets count in the final inventory.

The live worked model matched the [published problem](../research/olympiad/problems/last-counter.md). The [repository application checker](../research/olympiad/source/checks/verify-applications.py) passed. Reproduce it from the repository root with `python3 research/olympiad/source/checks/verify-applications.py`. This independent check counts trades by colour; the explicit legal order above witnesses its one candidate.

```sh
python3 - <<'PY'
for red in (8, 9):
    # Both desired bundles have four tickets. Each trade removes one ticket.
    possibilities = []
    trades = red - 4
    for a in range(trades + 1):
        for b in range(trades - a + 1):
            c = trades - a - b
            end = (red - 2*a + c, a - 2*b, b - 2*c)
            if end in ((2,1,1), (2,2,0)):
                possibilities.append(((a,b,c), end))
    print(red, possibilities)
    assert possibilities == ([((3,1,0),(2,1,1))] if red == 8 else [])
PY
```

## Daily link

The public daily button opened [3 December Warm-up Lattice Dash](https://alberttansinhon.com/math-arcade/#daily/2026-12-03). The player began at (0, 2) with the beacon at (3, 5). The copy control reported success. The browser's virtual clipboard had no data available for the attempted paste. Reopening the dated address in another tab reproduced both coordinates. This verifies address replay only for this run.

The checked results agreed. No game or archive release was needed.