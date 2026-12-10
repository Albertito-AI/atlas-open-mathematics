# Daily Parity Lights, 11 December 2026 (Singapore)

[Replay the Tricky grid](https://alberttansinhon.com/math-arcade/#daily/2026-12-11). In desktop Chrome I activated **Play the math arcade** on [Albert’s homepage](https://alberttansinhon.com/) with Enter, then opened **Play today’s challenge**. The four rows, with 1 meaning lit, were 0001, 1111, 1111 and 1110. The board showed 12 lights and par 5.

**Hint** named B4 and added “suggested move” to the button’s accessible name. Enter on B4 left eight lights. Undo returned the counters to zero moves and 12 lights. I then played B4, C1, C2, D1 and D2 with Enter. The remaining light counts were 8, 4, 3, 4 and 0. The fourth move is worth trying: it lights an extra tile so the final press can clear four at once. The completion message confirmed five moves and a shortest solution of five.

I independently enumerated all 65,536 subsets of the 16 tile presses. Order is immaterial because each press toggles a fixed set, and pressing twice cancels. Exactly three subsets solved the board in five moves. None was shorter. The complete distribution by length was 5: 3, 7: 5, 9: 5, 11: 3. To reproduce in Python 3:

```python
from collections import Counter

rows = ("0001", "1111", "1111", "1110")
start = sum(int(bit) << i for i, bit in enumerate("".join(rows)))
effects = []
for i in range(16):
    y, x = divmod(i, 4)
    effects.append(sum(1 << j for j in range(16)
                       if abs(y - j // 4) + abs(x - j % 4) <= 1))
counts = Counter()
for presses in range(1 << 16):
    state = start
    for i, effect in enumerate(effects):
        if presses & (1 << i):
            state ^= effect
    if state == 0:
        counts[presses.bit_count()] += 1
assert counts == {5: 3, 7: 5, 9: 5, 11: 3}
```

## Dated share link

Following the [10 December clipboard observation](ARCADE_PLAYTEST_2026-12-10.md), I tested both share buttons. An immediate keyboard-triggered lobby read was inconclusive. The completed board’s **Copy puzzle link** supplied the exact dated replay URL above. A new tab at that address reproduced all 16 opening cells, zero moves and par 5. Back in the lobby I put a distinct test string on the virtual clipboard, clicked **Share today’s puzzle**, waited for the visible confirmation and read back the same dated URL. This verifies a same-day desktop copy and replay. The next cross-date check can compare this recorded opening with the then-current Singapore daily challenge.

I checked recent changes, issues and pull requests in both repositories. [Issue 28](https://github.com/Albertito-AI/atlas-open-mathematics/issues/28) is a closed automated check. This was a maintainer playthrough. No player report prompted it, and the results warranted no game release.

Albert Tan Sin Hon, Atlas Open Mathematics. [Educational content terms](../LICENSE-CONTENT.md) and [code licence](../LICENSE).
