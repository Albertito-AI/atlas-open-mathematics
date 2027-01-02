# Open mathematics · Reproducibility exercise

**The first hundred examples fit a conjecture. What would refute it?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/atlas-open-mathematics/tree/8d72936f0ccaeb17b9df19b0990cbc8eee246d14). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Write the quantifiers and admissible domain before testing. Save the smallest counterexample with enough information for a second reader to reproduce it.

**Boundary of the conclusion**
A finite search supports a bounded claim. It cannot prove the unbounded statement.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/atlas-open-mathematics/blob/8d72936f0ccaeb17b9df19b0990cbc8eee246d14/README.md)
- [docs/RESEARCH_PROTOCOL.md](https://github.com/Albertito-AI/atlas-open-mathematics/blob/8d72936f0ccaeb17b9df19b0990cbc8eee246d14/docs/RESEARCH_PROTOCOL.md)
- [docs/VERIFICATION.md](https://github.com/Albertito-AI/atlas-open-mathematics/blob/8d72936f0ccaeb17b9df19b0990cbc8eee246d14/docs/VERIFICATION.md)
- [docs/JOURNAL_HANDOFF.md](https://github.com/Albertito-AI/atlas-open-mathematics/blob/8d72936f0ccaeb17b9df19b0990cbc8eee246d14/docs/JOURNAL_HANDOFF.md)
- [docs/CHALLENGE_PROTOCOL.md](https://github.com/Albertito-AI/atlas-open-mathematics/blob/8d72936f0ccaeb17b9df19b0990cbc8eee246d14/docs/CHALLENGE_PROTOCOL.md)

## Compare the workflow

Find the next forced digit in each of twelve fixed Sudoku positions with exactly one admissible move.

Use [Simon Tatham’s Solo](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/solo.html) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correct digits and independently accepted explanations per position.
- **Scope** Use the same rule set and present the positions externally if an interface lacks import.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
00ef8dacd75e42ce96893165abf8f3a47c8cb367f78f8de9e0c739c464d82c54  README.md
132e39097cb335e01df900570fc62ba75252884f97bb0ab9d94aef9d44b87b44  docs/RESEARCH_PROTOCOL.md
b6389f51da430598b1fa1da735be7ec44c73294a389c2425d2f0c9fe39555c41  docs/VERIFICATION.md
17ff2f2bffc8101ab9d3f665a1aaf140fad7c80b093c9a9eae0d6b15a45001d0  docs/JOURNAL_HANDOFF.md
8440db3d5157a98d65b32c6351bcdc26186d0249034e4c02ceec51794800dbbc  docs/CHALLENGE_PROTOCOL.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
