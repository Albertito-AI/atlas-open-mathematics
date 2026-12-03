// Exact packed row elimination for powers of the three-dimensional skew space.
// Example: node rank_binary.mjs 9 3 leading
// Also accepts "full" to measure the rank of the entire 3^n square matrix.
//
// In algebraic order the one-coordinate factors are A01, A02, A12.
// Reducing the two signs of a skew entry modulo 2 leaves its coefficient parity.
function binaryRank(copies, exponent, mode, timeBudgetMs = 170000) {
    const started = Date.now();
    const dimension = 3 ** copies;
    const order = mode === "leading" ? dimension - 1 : dimension;
    const parity = Array.from({length: dimension}, (_, index) => {
        let power = 1;
        for (let i = 0; i < exponent; i++) power = power * (index + 1) % 251;
        return power % 2;
    });
    // Pairs are [column digit, factor digit]. Equal row/column digits give zero.
    const choices = [[[1, 0], [2, 1]], [[0, 0], [2, 2]], [[0, 1], [1, 2]]];
    const rows = [];
    let nonzeroEntries = 0;
    for (let index = 0; index < order; index++) {
        const digits = new Uint8Array(copies);
        let value = index;
        for (let i = copies - 1; i >= 0; i--) {
            digits[i] = value % 3;
            value = Math.floor(value / 3);
        }
        const words = new Uint32Array(Math.ceil(order / 32));
        function collect(i, column, factorWord) {
            if (i === copies) {
                if (column < order && parity[factorWord]) {
                    words[column >>> 5] |= 1 << (column & 31);
                    nonzeroEntries++;
                }
                return;
            }
            for (const [columnDigit, factorDigit] of choices[digits[i]]) {
                collect(i + 1, 3 * column + columnDigit, 3 * factorWord + factorDigit);
            }
        }
        collect(0, 0, 0);
        const hex = [];
        for (let i = words.length - 1; i >= 0; i--) {
            hex.push(words[i] ? words[i].toString(16).padStart(8, "0") : "00000000");
        }
        rows.push(BigInt("0x" + hex.join("")));
    }
    const buildMs = Date.now() - started;
    const lowBitIndex = bits => 31 - Math.clz32(bits & -bits);
    let rank = 0;
    for (let column = 0; column < order; ) {
        if (Date.now() - started > timeBudgetMs) {
            throw new Error("Time budget exceeded at column " + column);
        }
        const width = Math.min(10, order - column);
        const patterns = 1 << width;
        const mask = BigInt(patterns - 1);
        const lowPivots = Array(width).fill(0);
        const pivots = Array(width).fill(0n);
        let found = 0;
        for (let scan = rank; scan < order && found < width; scan++) {
            let bits = Number(rows[scan] & mask);
            let used = 0;
            while (bits) {
                const bit = lowBitIndex(bits);
                if (!lowPivots[bit]) {
                    lowPivots[bit] = bits;
                    let pivotRow = rows[scan];
                    for (let u = used; u; u &= u - 1) pivotRow ^= pivots[lowBitIndex(u)];
                    pivots[bit] = pivotRow;
                    rows[scan] = rows[rank + found];
                    rows[rank + found] = 0n;
                    found++;
                    break;
                }
                used |= 1 << bit;
                bits ^= lowPivots[bit];
            }
        }
        // Each resulting basis row has a single 1 in the pivot columns of the
        // panel. Columns that lack a pivot can contain other dependent bits.
        for (let bit = width - 1; bit >= 0; bit--) {
            if (!lowPivots[bit]) continue;
            for (let extra = lowPivots[bit] ^ (1 << bit); extra; extra &= extra - 1) {
                const other = lowBitIndex(extra);
                if (lowPivots[other]) pivots[bit] ^= pivots[other];
            }
        }
        const table = Array(patterns).fill(0n);
        for (let bits = 1; bits < patterns; bits++) {
            table[bits] = table[bits & (bits - 1)] ^ pivots[lowBitIndex(bits)];
        }
        rank += found;
        const shift = BigInt(width);
        for (let i = rank; i < order; i++) {
            const row = rows[i];
            const reduced = row ^ table[Number(row & mask)];
            if (reduced & mask) throw new Error("Panel reduction failed");
            rows[i] = reduced >> shift;
        }
        column += width;
    }
    return {copies, exponent, mode, order, nonzeroEntries, rank,
            determinant: Number(rank === order), buildMs, totalMs: Date.now() - started};
}

const [copiesText, exponentText, mode] = process.argv.slice(2);
if (!["3", "5", "7", "9"].includes(copiesText) ||
    !["3", "7"].includes(exponentText) ||
    !["leading", "full"].includes(mode)) {
    throw new Error("Usage: node rank_binary.mjs {3|5|7|9} {3|7} {leading|full}");
}
console.log(JSON.stringify(binaryRank(Number(copiesText), Number(exponentText), mode)));
