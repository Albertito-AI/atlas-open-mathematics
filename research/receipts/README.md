# Merkle receipts for research

[Albert Tan Sin Hon · Tan Rank Lab rights and verification terms](../rank_lab/RIGHTS.md)

**Atlas Open Mathematics · Research prototype · atlas-receipt-v1**

A claim, its input data and its replay log can travel together under one 32-byte commitment. A reader who already knows the intended root can check the exact files under stable labels. This is a local use of established cryptography. The implementation performs no network, ledger, wallet or transaction operations.

## Reproduce a receipt

From the repository root, use a fresh destination for each build. Shell redirection can overwrite an existing file. Use Python 3.10 or later. The second verifier uses only Node built-ins.

~~~sh
python -B research/receipts/receipt.py build method=research/receipts/receipt.py verifier=research/receipts/verify.mjs > receipt.json
python -B research/receipts/receipt.py verify receipt.json --root "$TRUSTED_ROOT" method=research/receipts/receipt.py verifier=research/receipts/verify.mjs
node research/receipts/verify.mjs receipt.json --root "$TRUSTED_ROOT" method=research/receipts/receipt.py verifier=research/receipts/verify.mjs
python -B -m unittest discover -s research/receipts -v
~~~

The producer records the manifest's root separately. The verifier supplies TRUSTED_ROOT from a trusted copy retained independently of the files under test. Comparing with a value taken from the same untrusted manifest checks only internal consistency. Editing a file and replacing the manifest and root together defeats that test. Both verifiers return the root on success and a nonzero status on failure.

For a linked successor, insert `--previous "$PREVIOUS_ROOT"` before the bindings in all three commands. Supply the prior root independently. To verify earlier records, replay each in turn with its original files. The link alone cannot establish that an earlier record exists, that it was created first, or that no forks exist.

## Protocol

- Supply 1 to 128 unique ASCII labels matching `[a-z0-9][a-z0-9._-]{0,63}`. Each label identifies a caller-selected regular file. Both implementations reject a final symbolic link. Use trusted, stable local directories. The tools do not protect against concurrent changes. File paths are excluded from the receipt. Maximum combined input size is 64 MiB. Maximum manifest size is 65,536 bytes.
- H denotes SHA-256. Integers are unsigned and big-endian. The plus sign below means concatenation of bytes. Prefixes 00, 01 and 02 represent single hexadecimal bytes. Hash inputs use raw digest bytes. The manifest renders digests as 64 lower-case hexadecimal characters.
- Sort by ASCII label. Each leaf is H(00 + one-byte label length + label + eight-byte file length + H(exact file bytes)). Line endings matter.
- A one-leaf tree is its leaf. For larger trees split after the largest power of two strictly smaller than the leaf count. Compute H(01 + left subtree + right subtree). The Node implementation instead pairs adjacent digests and carries an odd final digest up unchanged. The split and domain separation follow [RFC 9162 §2.1.1](https://www.rfc-editor.org/rfc/rfc9162.html#section-2.1.1). The file payload and final wrapper are specific to this project.
- Link bytes are 00 for genesis or 01 followed by the 32-byte previous root. The final root is H(02 + ASCII atlas-receipt-v1 + two-byte leaf count + link bytes + tree digest).
- The manifest is compact ASCII JSON with sorted keys, no spaces and one final LF. Top-level keys are files, previous, root, tree and version. Each files entry has bytes, label and sha256. Previous is null for genesis. The verifiers reconstruct the entire canonical byte sequence from caller arguments and compare it byte for byte. They never follow paths in a manifest or interpret it as executable input.

## Test vector and limits

For labels a, b and c containing respectively the ASCII bytes abc without a newline, the empty string and the two bytes 00 ff, the genesis root is

~~~text
b2fb0013c4788da635c0e018e1ec7f04f878e53e7b45c7c0ae50b20a500143c0
~~~

Changing the predecessor to 32 zero bytes yields

~~~text
e6be80dfce3592bf70f634a064e28ef229ac653ff366285fe0d5c07b8b1ebb8e
~~~

The tests include a record rewritten together with its root. It passes with the substituted root and fails with the original trusted root. Preserve a trusted anchor and the original artefacts separately. Treat public digests and labels as potentially disclosive.

A match gives evidence of byte integrity relative to the supplied root. It establishes neither truth nor novelty, authorship, identity, independent review, date, priority, consensus, availability or mathematical correctness. This prototype makes no claim that a rank formula supplies cryptographic security. It has no signature scheme, public transparency log, inclusion proof API or independent security audit. Prepared with OpenAI Codex for Albert Tan Sin Hon's programme. Working record only.

## Tan Rank Lab release

Use the release revision of this checkout beside a checkout named atlas-quant at [2bfd730](https://github.com/Albertito-AI/atlas-quant/commit/2bfd73018bc4de81022da3f902902bd784f7ed94). Ensure original LF endings. Compare the root with your dated copy before use. The following commands run in Bash from the mathematics repository.

~~~sh
ROOT=3698ac9ebb96f2526cfc7988ff204be3d8e3ef8547e6cf4c0ceda5050f5774f2
files=(note=research/rank_lab/Atlas_Rank_Formula.pdf math=research/rank_lab/reference.json five=research/rank_lab/five.md economics=../atlas-quant/research/incentives/reference.json signed=research/rank_lab/signed.md bounds=research/rank_lab/thirteen.md frontier=research/rank_lab/frontier.json referee=research/rank_lab/referee.txt manual=research/rank_lab/manual.md assignment=research/rank_lab/start.json rights=research/rank_lab/RIGHTS.md)
python3 research/receipts/receipt.py verify research/receipts/reference.json --root "$ROOT" "${files[@]}"
node research/receipts/verify.mjs research/receipts/reference.json --root "$ROOT" "${files[@]}"
~~~
