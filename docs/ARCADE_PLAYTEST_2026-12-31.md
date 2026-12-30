# Thursday playtest, 31 December 2026 (Singapore)

## Sudoku warm-up RPQTQ8

[Replay the opening, seed 1675828736](https://alberttansinhon.com/math-arcade/#play/sudoku/0/1675828736). This was a maintainer playthrough in desktop Chrome. After the [30 December playtest](ARCADE_PLAYTEST_2026-12-30.md), the recent issue, pull request and commit checks across the maths and Pages repositories identified no new player report to prioritise.

From the [public homepage](https://alberttansinhon.com/), Enter on “Play the Maths Arcade” opened the lobby. “Warm up with Sudoku” dealt 40 clues. Row 7 lacked 3 and 6. Column 6 already contained a 3 at row 8. As a feedback check, entering 3 at row 7, column 6 marked the cell as a duplicate. Changing it to 6 cleared the warning. Reloading the seeded URL restored the 6 and showed 41 of 81 cells filled. “Hint” pointed to row 2, column 2 and invited me to cross out digits. That square had exactly one candidate, 6. The hint left the deduction to the player.

I transcribed the opening from the labelled grid cells. Each line is one row and zero denotes a blank.

```text
000000003
008329051
092050086
004600000
071804509
600207030
185940027
000003040
043072618
```

An independent search enumerated completions by selecting a blank with the fewest candidates and trying each digit allowed by its row, column and box. It found exactly one completion. Entering the remaining digits through the keyboard controls produced “Puzzle complete”, 81 of 81 cells filled and the correct initial clue count of 40.

I also tested “Share today’s puzzle” from the lobby. On two initial clicks the confirmation appeared but the browser clipboard reader returned empty. With a known test string on the clipboard, pressing Enter on the same control replaced it with the [31 December daily link](https://alberttansinhon.com/math-arcade/#daily/2026-12-31). Opening the copied link displayed Target Forge. The cause of the initial empty reads was unconfirmed. A further pointer check, starting with a known clipboard value and reading after confirmation, also copied the correct dated link.

No game or teaching release was made. The earlier [offline classroom ZIP browser check](ARCADE_PLAYTEST_2026-12-27.md) remains open.
